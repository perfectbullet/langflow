# 思考模式

DeepSeek 模型支持思考模式：在输出最终回答之前，模型会先输出一段思维链内容，以提升最终答案的准确性。

## 思考模式开关与思考强度控制

|           | 控制参数（OpenAI 格式）                              | 控制参数（Anthropic 格式）                              | 控制参数（Responses API 格式）                                             |
| --------- | -------------------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------ |
| 思考模式开关(1) | `{"thinking": {"type": "enabled/disabled"}}` | `{"thinking": {"type": "enabled/disabled"}}`    | `{"reasoning": {"effort": "none/low/high/max"}}` / (none 表示关闭思考模式) |
| 思考强度控制(2) | `{"reasoning_effort": "low/high/max"}`       | `{"output_config": {"effort": "low/high/max"}}` | `{"reasoning": {"effort": "none/low/high/max"}}` / (none 表示关闭思考模式) |

(1) 思考模式默认打开，且 effort 默认为 `high` /&#x20;
(2) 用户设置的 effort 与模型推理 effort 映射表如下：

| 请求传入 effort | 实际映射 effort |
| ----------- | ----------- |
| minimal     | low         |
| low         | low         |
| medium      | high        |
| high        | high        |
| xhigh       | high        |
| max         | max         |
| ultra       | max         |

您在 OpenAI SDK 中使用 Chat Completion 设置 `thinking` 参数时，需要将 `thinking` 参数传入 `extra_body` 中：

```python
response = client.chat.completions.create(
  model="deepseek-flash",
  # ...
  reasoning_effort="high",
  extra_body={"thinking": {"type": "enabled"}},
)
```

## 输入输出参数

思考模式不支持 `temperature`、`presence_penalty`、`frequency_penalty` 参数。请注意，为了兼容已有软件，设置参数不会报错，但也不会生效。

`top_p` 的行为因模型而异：

- `deepseek-flash`：仅在思考模式下生效，有效取值范围为 `0.95`–`1.0`，低于 `0.95` 的取值会按 `0.95` 处理。在非思考模式下，该参数恒为 `1.0`，传入的值会被忽略。
- `deepseek-v4-pro`：思考模式下会忽略传入值（启用工具调用时固定为 `0.95`，否则为 `1.0`）；非思考模式下生效。即使提供了 `tools`，将 `tool_choice` 设为 `none` 也会关闭工具调用。

在思考模式下，思维链内容通过 `reasoning_content` 参数返回，与 `content` 同级。在后续轮次的请求中，`reasoning_content` 是否需要回传、是否会被拼接进上下文，取决于请求是否携带 `tools` 参数：

- 若请求**携带 `tools` 参数**：历史轮次的 `reasoning_content` 均应回传给 API，并会被拼接进上下文。详见[工具调用](#tool-calls)。
- 若请求**未携带 `tools` 参数**：`reasoning_content` 无需回传；即使传入 API，也会被忽略，不会拼接进上下文。详见[多轮对话拼接](#多轮对话拼接)。

## 多轮对话拼接

在每一轮对话过程中，模型会输出思维链内容（`reasoning_content`）和最终回答（`content`）。如果请求未携带 `tools` 参数，则在下一轮对话中，之前轮输出的思维链内容不会被拼接到上下文中，如下图所示：

![](https://api-docs.deepseek.com/zh-cn/img/deepseek_r1_multiround_example_cn.jpeg)

### 样例代码

下面的代码以 Python 语言为例，展示了如何访问思维链和最终回答，以及如何在多轮对话中进行上下文拼接。

**非流式**

```python
from openai import OpenAI
client = OpenAI(api_key="<DeepSeek API Key>", base_url="https://api.deepseek.com")

# Turn 1
messages = [{"role": "user", "content": "9.11 and 9.8, which is greater?"}]
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

reasoning_content = response.choices[0].message.reasoning_content
content = response.choices[0].message.content

# Turn 2
# The reasoning_content will be ignored by the API
messages.append(response.choices[0].message)
messages.append({'role': 'user', 'content': "How many Rs are there in the word 'strawberry'?"})
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)
# ...
```

**流式**

```python
from openai import OpenAI
client = OpenAI(api_key="<DeepSeek API Key>", base_url="https://api.deepseek.com")

# Turn 1
messages = [{"role": "user", "content": "9.11 and 9.8, which is greater?"}]
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
    stream=True,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

reasoning_content = ""
content = ""

for chunk in response:
    if chunk.choices[0].delta.reasoning_content:
        reasoning_content += chunk.choices[0].delta.reasoning_content
    else:
        content += chunk.choices[0].delta.content

# Turn 2
# The reasoning_content will be ignored by the API
messages.append({"role": "assistant", "reasoning_content": reasoning_content, "content": content})
messages.append({'role': 'user', 'content': "How many Rs are there in the word 'strawberry'?"})
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
    stream=True,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)
# ...
```

<a id="tool-calls"></a>

## 工具调用

DeepSeek 模型的思考模式支持工具调用功能。模型在输出最终答案之前，可以进行多轮的思考与工具调用，以提升答案的质量。其调用模式如下图所示：

![](https://api-docs.deepseek.com/zh-cn/img/thinking_with_tools.jpg)

请注意，携带了 `tools` 参数的请求，在后续所有请求中，必须完整回传 `reasoning_content` 给 API——即使该轮模型未实际进行工具调用。若您的代码中未正确回传 `reasoning_content`，API 会返回 400 报错。正确回传方法请您参考下面的样例代码。

### 样例代码

下面是一个简单的在思考模式下进行工具调用的样例代码：

```python
import os
import json
from openai import OpenAI
from datetime import datetime

# The definition of the tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_date",
            "description": "Get the current date",
            "parameters": { "type": "object", "properties": {} },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather of a location, the user should supply the location and date.",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": { "type": "string", "description": "The city name" },
                    "date": { "type": "string", "description": "The date in format YYYY-mm-dd" },
                },
                "required": ["location", "date"],
            },
        },
    },
]

# The mocked version of the tool calls
def get_date_mock():
    return datetime.now().strftime("%Y-%m-%d")

def get_weather_mock(location, date):
    return "Cloudy 7~13°C"

TOOL_CALL_MAP = {
    "get_date": get_date_mock,
    "get_weather": get_weather_mock,
}

def run_turn(turn, messages):
    sub_turn = 1
    while True:
        response = client.chat.completions.create(
            model='deepseek-flash',
            messages=messages,
            tools=tools,
            reasoning_effort="high",
            extra_body={ "thinking": { "type": "enabled" } },
        )
        messages.append(response.choices[0].message)
        reasoning_content = response.choices[0].message.reasoning_content
        content = response.choices[0].message.content
        tool_calls = response.choices[0].message.tool_calls
        print(f"Turn {turn}.{sub_turn}\n{reasoning_content=}\n{content=}\n{tool_calls=}")
        # If there is no tool calls, then the model should get a final answer and we need to stop the loop
        if tool_calls is None:
            break
        for tool in tool_calls:
            tool_function = TOOL_CALL_MAP[tool.function.name]
            tool_result = tool_function(**json.loads(tool.function.arguments))
            print(f"tool result for {tool.function.name}: {tool_result}\n")
            messages.append({
                "role": "tool",
                "tool_call_id": tool.id,
                "content": tool_result,
            })
        sub_turn += 1
    print()

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url=os.environ.get('DEEPSEEK_BASE_URL'),
)

# The user starts a question
turn = 1
messages = [{
    "role": "user",
    "content": "How's the weather in Hangzhou Tomorrow",
}]
run_turn(turn, messages)

# The user starts a new question
turn = 2
messages.append({
    "role": "user",
    "content": "How's the weather in Guangzhou Tomorrow",
})
run_turn(turn, messages)
```

在 Turn 1 的每个子请求中，都携带了该 Turn 下产生的 `reasoning_content` 给 API，从而让模型继续之前的思考。`response.choices[0].message` 携带了 `assistant` 消息的所有必要字段，包括 `content`、`reasoning_content`、`tool_calls`。简单起见，可以直接用如下代码将消息 append 到 messages 结尾：

```
messages.append(response.choices[0].message)
```

这行代码等价于：

```
messages.append({
    'role': 'assistant',
    'content': response.choices[0].message.content,
    'reasoning_content': response.choices[0].message.reasoning_content,
    'tool_calls': response.choices[0].message.tool_calls,
})
```

且在 Turn 2 的请求中，我们仍然携带着 Turn1 所产生的 `reasoning_content` 给 API。

该代码的样例输出如下：

```text
Turn 1.1
reasoning_content="The user is asking about the weather in Hangzhou tomorrow. I need to get tomorrow's date first, then call the weather function."
content="Let me check tomorrow's weather in Hangzhou for you. First, let me get tomorrow's date."
tool_calls=[ChatCompletionMessageFunctionToolCall(id='call_00_kw66qNnNto11bSfJVIdlV5Oo', function=Function(arguments='{}', name='get_date'), type='function', index=0)]
tool result for get_date: 2026-04-19

Turn 1.2
reasoning_content="Today is 2026-04-19, so tomorrow is 2026-04-20. Now I'll call the weather function for Hangzhou."
content=''
tool_calls=[ChatCompletionMessageFunctionToolCall(id='call_00_H2SCW6136vWJGq9SQlBuhVt4', function=Function(arguments='{"location": "Hangzhou", "date": "2026-04-20"}', name='get_weather'), type='function', index=0)]
tool result for get_weather: Cloudy 7~13°C

Turn 1.3
reasoning_content='The weather result is in. Let me share this with the user.'
content="Here's the weather forecast for **Hangzhou tomorrow (April 20, 2026)**:\n\n- 🌤 **Condition:** Cloudy  \n- 🌡 **Temperature:** 7°C ~ 13°C (45°F ~ 55°F)\n\nIt'll be on the cooler side, so you might want to bring a light jacket if you're heading out! Let me know if you need anything else."
tool_calls=None

Turn 2.1
reasoning_content='The user is asking about the weather in Guangzhou tomorrow. Today is 2026-04-19, so tomorrow is 2026-04-20. I can directly call the weather function.'
content=''
tool_calls=[ChatCompletionMessageFunctionToolCall(id='call_00_8URkLt5NjmNkVKhDmMcNq9Mo', function=Function(arguments='{"location": "Guangzhou", "date": "2026-04-20"}', name='get_weather'), type='function', index=0)]
tool result for get_weather: Cloudy 7~13°C

Turn 2.2
reasoning_content='The weather result for Guangzhou is the same as Hangzhou. Let me share this with the user.'
content="Here's the weather forecast for **Guangzhou tomorrow (April 20, 2026)**:\n\n- 🌤 **Condition:** Cloudy  \n- 🌡 **Temperature:** 7°C ~ 13°C (45°F ~ 55°F)\n\nIt'll be cool and cloudy, so a light jacket would be a good idea if you're going out. Let me know if there's anything else you'd like to know!"
tool_calls=None
```






# 多轮对话

本指南将介绍如何使用 DeepSeek `/chat/completions` API 进行多轮对话。

DeepSeek `/chat/completions` API 是一个“无状态” API，即服务端不记录用户请求的上下文，用户在每次请求时，**需将之前所有对话历史拼接好后**，传递给对话 API。

使用 [联网工具](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md) 或 [模型内容安全](https://api-docs.deepseek.com/zh-cn/guides/safety.md) 的请求，历史的回传方式不同，见 [联网工具 - 多轮对话](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#multi-turn)。

下面的代码以 Python 语言，展示了如何进行上下文拼接，以实现多轮对话。

```python
from openai import OpenAI
client = OpenAI(api_key="<DeepSeek API Key>", base_url="https://api.deepseek.com")

# Round 1
messages = [{"role": "user", "content": "What's the highest mountain in the world?"}]
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
)

messages.append(response.choices[0].message)
print(f"Messages Round 1: {messages}")

# Round 2
messages.append({"role": "user", "content": "What is the second?"})
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
)

messages.append(response.choices[0].message)
print(f"Messages Round 2: {messages}")
```

***

在**第一轮**请求时，传递给 API 的 `messages` 为：

```json
[
    {"role": "user", "content": "What's the highest mountain in the world?"}
]
```

在**第二轮**请求时：

1. 要将第一轮中模型的输出添加到 `messages` 末尾
2. 将新的提问添加到 `messages` 末尾

最终传递给 API 的 `messages` 为：

```json
[
    {"role": "user", "content": "What's the highest mountain in the world?"},
    {"role": "assistant", "content": "The highest mountain in the world is Mount Everest."},
    {"role": "user", "content": "What is the second?"}
]
```



# JSON Output

在很多场景下，用户需要让模型严格按照 JSON 格式来输出，以实现输出的结构化，便于后续逻辑进行解析。

DeepSeek 提供了 JSON Output 功能，来确保模型输出合法的 JSON 字符串。

## 注意事项

1. 设置 `response_format` 参数为 `{'type': 'json_object'}`。
2. 用户传入的 system 或 user prompt 中必须含有 `json` 字样，并给出希望模型输出的 JSON 格式的样例，以指导模型来输出合法 JSON。
3. 需要合理设置 `max_tokens` 参数，防止 JSON 字符串被中途截断。
4. **在使用 JSON Output 功能时，如果模型的输出无法被识别为 JSON，API 会将其中的非 JSON 内容替换为空格（`U+0020`），因此返回的 `content` 可能仅包含空格（看起来为空，此时 `finish_reason` 仍可能是 `stop`）。您可以尝试修改 prompt 以缓解此类问题，并在代码中对空的 `content` 做兜底处理（例如重试请求）。**

## 样例代码

这里展示了使用 JSON Output 功能的完整 Python 代码：

```python
import json
from openai import OpenAI

client = OpenAI(
    api_key="<your api key>",
    base_url="https://api.deepseek.com",
)

system_prompt = """
The user will provide some exam text. Please parse the "question" and "answer" and output them in JSON format.

EXAMPLE INPUT:
Which is the highest mountain in the world? Mount Everest.

EXAMPLE JSON OUTPUT:
{
    "question": "Which is the highest mountain in the world?",
    "answer": "Mount Everest"
}
"""

user_prompt = "Which is the longest river in the world? The Nile River."

messages = [{"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}]

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
    response_format={
        'type': 'json_object',
    },
)

print(json.loads(response.choices[0].message.content))
```

模型将会输出：

```
{
    "question": "Which is the longest river in the world?",
    "answer": "The Nile River"
}
```


# Tool Calls

Tool Calls 让模型能够调用外部工具，来增强自身能力。

***

## 非思考模式

### 样例代码

这里以获取用户当前位置的天气信息为例，展示了使用 Tool Calls 的完整 Python 代码。

Tool Calls 的具体 API 格式请参考[对话补全](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion.md)文档。

```python
from openai import OpenAI

def send_messages(messages):
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=messages,
        tools=tools,
        extra_body={"thinking": {"type": "disabled"}},
    )
    return response.choices[0].message

client = OpenAI(
    api_key="<your api key>",
    base_url="https://api.deepseek.com",
)

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather of a location, the user should supply a location first.",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and state, e.g. San Francisco, CA",
                    },
                },
                "required": ["location"],
            },
        },
    },
]

messages = [{"role": "user", "content": "How's the weather in Hangzhou, Zhejiang?"}]
message = send_messages(messages)
print(f"User>\t {messages[0]['content']}")

tool = message.tool_calls[0]
messages.append(message)

messages.append({"role": "tool", "tool_call_id": tool.id, "content": "24℃"})
message = send_messages(messages)
print(f"Model>\t {message.content}")
```

这个例子的执行流程如下：

1. 用户：询问现在的天气
2. 模型：返回 function `get_weather({location: 'Hangzhou'})`
3. 用户：调用 function `get_weather({location: 'Hangzhou'})`，并传给模型。
4. 模型：返回自然语言，"The current temperature in Hangzhou is 24°C."

注：上述代码中 `get_weather` 函数功能需由用户提供，模型本身不执行具体函数。

***

## 思考模式

从 DeepSeek-V3.2 开始，API 支持了思考模式下的工具调用能力，详见[思考模式](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode.md#tool-calls)。

***

<a id="deferred-tool-loading"></a>

## 延迟加载工具

部分 Agent 客户端拥有很大的工具目录，但在一次对话中只想让模型看到少数几个工具。延迟加载工具（也叫动态加载工具或工具搜索）让客户端可以控制哪些工具定义进入模型上下文：可以先声明工具、等需要时再加载，也可以只在需要时才提供工具定义。这可以缩小上下文，也让模型更容易选择工具。

各 API 格式的支持情况如下：

| 能力                    | Anthropic API       | Responses API                    | Chat Completion API |
| --------------------- | ------------------- | -------------------------------- | ------------------- |
| 工具暂不放进 prompt，等加载后再使用 | 支持（`defer_loading`） | 支持（工具在 `tool_search_output` 中提供） | 不支持                 |
| 在对话中途加载工具             | 支持                  | 支持                               | 不支持                 |
| 模型支持                  | `deepseek-flash`    | `deepseek-flash`                 | —                   |

目前，`deepseek-v4-pro` 不支持延迟加载：Anthropic API 会忽略 `defer_loading`、`tool_addition` 和 `tool_reference` 的加载效果（`tool_reference` 会按工具名纯文本处理），所有已声明的工具从一开始就可用；Responses API 的 `tool_search` 工具声明以及 `tool_search_call` / `tool_search_output` item 也不会生效。

已加载的工具属于对话历史的一部分。API 是无状态的，因此后续每次请求都要回传完整对话历史（包括加载记录）；在 Anthropic API 中，还要把被延迟加载的工具以 `defer_loading: true` 继续声明在顶层 `tools` 数组中。工具加载后，在本次对话的剩余部分一直可用。

延迟加载也有利于上下文缓存：被延迟的工具定义不会进入开头的 system 提示词，加载工具时新的 schema 会追加在已有历史之后，而不是改动请求开头，因此之前已经落盘的缓存前缀仍然有效，只有新追加的部分是新增输入（缓存未命中）。相比之下，改变顶层 `tools` 数组中非延迟加载的工具集合会改变开头的提示词，可能导致之前的缓存前缀无法匹配。详见[上下文硬盘缓存](https://api-docs.deepseek.com/zh-cn/guides/kv_cache.md)。

### Anthropic API

在顶层 `tools` 数组中，把需要延迟加载的工具标记为 `defer_loading: true`。这些工具会被声明，但初始不会展示给模型；请求中至少要有一个工具不带 `defer_loading`。

对于 `system_prompt_update` 为 `in-history` 的模型（见[模型列表 API](https://api-docs.deepseek.com/zh-cn/api/list-models.md#responses)），对话中途的 `system` 消息会更新当前生效的 system 提示词；冲突时以更晚的为准（此前的 `system` 消息仍保留在历史中，不冲突的指令仍可能生效）。详见[对话中途的 system 消息](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md#mid-conversation-system-messages)。

当某个 `tool_reference` 块引用该工具时，工具会被加载。`tool_reference` 可以出现在以下两个位置：

- `user` 消息中 `tool_result` 块的 `content` 里；
- 对话中途 `system` 消息的 `tool_addition` 块的 `tool` 字段里。

使用 `tool_result` 时，客户端通常会提供一个普通工具（例如 `search_tools`）供模型调用并传入查询。被延迟的工具 schema 仍然不可见，因此模型需要其它途径知道可以加载哪些工具：可以在搜索工具的描述中说明工具目录，也可以插入一条 `system` 消息列出可加载的延迟工具。模型调用 `search_tools` 后，在下一次请求中把这条 assistant `tool_use` 块和对应的 `tool_result` 追加到历史里，并把命中的工具以 `tool_reference` 块的形式返回：

```json
{
  "model": "deepseek-flash",
  "max_tokens": 1024,
  "thinking": {"type": "disabled"},
  "tools": [
    {
      "name": "search_tools",
      "description": "Search the tool catalog for tools that can help with the user's request.",
      "input_schema": {
        "type": "object",
        "properties": {"query": {"type": "string"}},
        "required": ["query"]
      }
    },
    {
      "name": "get_weather",
      "description": "Get the current weather for a city.",
      "input_schema": {
        "type": "object",
        "properties": {"city": {"type": "string"}},
        "required": ["city"]
      },
      "defer_loading": true
    }
  ],
  "messages": [
    {"role": "user", "content": "杭州天气怎么样？"},
    {
      "role": "assistant",
      "content": [
        {"type": "tool_use", "id": "toolu_1", "name": "search_tools", "input": {"query": "weather"}}
      ]
    },
    {
      "role": "user",
      "content": [
        {
          "type": "tool_result",
          "tool_use_id": "toolu_1",
          "content": [{"type": "tool_reference", "tool_name": "get_weather"}]
        },
        {"type": "text", "text": "Continue."}
      ]
    }
  ]
}
```

`get_weather` 在历史的这个位置被加载，因此模型可以在同一次响应中调用它：

```json
{
  "stop_reason": "tool_use",
  "content": [
    {"type": "tool_use", "id": "toolu_2", "name": "get_weather", "input": {"city": "Hangzhou"}}
  ]
}
```

如果不想等待模型发起搜索调用，也可以在对话中途的 `system` 消息里直接放入 `tool_addition` 块来加载工具：

```json
{
  "role": "system",
  "content": [
    {"type": "tool_addition", "tool": {"type": "tool_reference", "name": "get_weather"}}
  ]
}
```

对话中途只支持增加工具：`tool_addition` 块或 `tool_reference` 块引用的工具都必须在顶层 `tools` 数组中声明。不支持 `tool_removal` 和内联 `tool_definition` 块。延迟加载不能与 `deepseek_web_search`、`deepseek_read_url` 同时使用。

### Responses API

Responses API 中，顶层 `tools` 数组里声明的 function 工具从一开始就可用，额外的工具通过 `tool_search` 在对话中途加载。发送一个在 `tools` 里包含客户端执行的 `tool_search` 工具的请求，它的 `description` 和 `parameters` 会告诉模型何时搜索、传什么参数。下面的例子关闭了思考模式，因此后续请求不需要回传思考 item：

```json
{
  "model": "deepseek-flash",
  "reasoning": {"effort": "none"},
  "tools": [
    {
      "type": "tool_search",
      "execution": "client",
      "description": "Search for tools that can help with the user's request.",
      "parameters": {
        "type": "object",
        "properties": {"query": {"type": "string"}},
        "required": ["query"]
      }
    }
  ],
  "input": "杭州天气怎么样？"
}
```

当模型需要工具时，它会返回一个 `tool_search_call` 输出 item。下面的 `tsc_1` 和 `call_1` 分别是 item `id` 和 `call_id` 的占位值：

```json
{
  "type": "tool_search_call",
  "id": "tsc_1",
  "call_id": "call_1",
  "execution": "client",
  "status": "completed",
  "arguments": {"query": "weather"}
}
```

客户端在自己的工具目录中搜索，然后发送新的请求。新请求要重复原始输入和 `tool_search_call` item，并增加一个具有相同 `call_id` 的 `tool_search_output` item，在其自身的 `tools` 字段中放入命中工具的完整定义。回传 `tool_search_call` item 时，只需要 `type`、`call_id`、`execution` 和 `arguments`：

```json
{
  "model": "deepseek-flash",
  "reasoning": {"effort": "none"},
  "tools": [
    {
      "type": "tool_search",
      "execution": "client",
      "description": "Search for tools that can help with the user's request.",
      "parameters": {
        "type": "object",
        "properties": {"query": {"type": "string"}},
        "required": ["query"]
      }
    }
  ],
  "input": [
    {"role": "user", "content": "杭州天气怎么样？"},
    {
      "type": "tool_search_call",
      "call_id": "call_1",
      "execution": "client",
      "arguments": {"query": "weather"}
    },
    {
      "type": "tool_search_output",
      "call_id": "call_1",
      "execution": "client",
      "tools": [
        {
          "type": "function",
          "name": "get_weather",
          "description": "Get the current weather for a city.",
          "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"]
          }
        }
      ]
    }
  ]
}
```

`tool_search_output.tools` 中的工具从输入的该位置起可用。模型可以像普通 function 工具一样调用它们；把每个结果作为 `function_call_output` item 返回并继续对话即可。仅支持 `execution: "client"`，服务端不执行工具搜索。`tool_search` 不能与 `deepseek_web_search`、`deepseek_read_url` 同时使用。

开启思考模式时，还要回传模型的 `reasoning` 输出 item，或者原样使用 API 返回的 `call_id`，以便服务端恢复思考内容。

### Chat Completion API

Chat Completion API 不支持延迟加载。`tools` 中的每个工具从请求开始时就对模型可用。要改变可用工具，只需在下一次请求中传入完整的新 `tools` 数组；对话历史不记录工具定义。

***

## 在对话中间插入工具调用

在部分 Agent 场景中，客户端需要把并非由模型生成的工具调用及其结果，插入到对话历史的中间。三种 API 格式都接受这样的历史，但要求的消息排列方式不同：

- **Anthropic API**：包含 `tool_use` 块的 assistant 消息后面必须紧跟一条 `user` 消息，且该消息开头的块是 `tool_result`，每个 `tool_use` ID 对应一个。
- **Responses API**：`function_call` 输入 item 后面必须紧跟具有相同 `call_id` 的 `function_call_output` item，且中间不能出现其它 message item；同一组调用的输出可以按任意顺序出现。
- **Chat Completion API**：带 `tool_calls` 的 assistant 消息后面必须紧跟每次调用对应的一条 `tool` 消息，且 `tool_call_id` 要匹配。API 会校验配对关系并拒绝重复 ID，但不会校验这些调用是否由模型生成，也不会校验工具是否已在 `tools` 中声明。

插入工具调用并不会声明或加载工具。在 Anthropic 和 Responses API 中，如果工具定义还不在对话里，请使用上文的延迟加载机制；在 Chat Completion API 中，只有当工具出现在顶层 `tools` 数组中时模型才能调用它，插入调用并不会把它加进去。

### 在对话中间插入 system 消息

三种 API 格式都支持在对话中间插入 `system` 消息：Anthropic 和 Chat Completion 格式使用 `role: "system"` 的消息，Responses API 使用 role 为 `system` 的 `message` item。`system` 消息不能把工具调用和它的结果拆开。

***

## `strict` 模式（Beta）

在 `strict` 模式下，模型在输出 Function 调用时会严格遵循 Function 的 JSON Schema 的格式要求，以确保模型输出的 Function 符合用户的定义。在思考与非思考模式下的工具调用，均可使用 `strict` 模式。

要使用 `strict` 模式，需要：

1. 用户需要设置 `base_url="https://api.deepseek.com/beta"` 来开启 Beta 功能
2. 在传入的 `tools` 列表中，所有 `function` 均需设置 `strict` 属性为 `true`
3. 服务端会对用户传入的 Function 的 JSON Schema 进行校验，如不符合规范，或遇到服务端不支持的 JSON Schema 类型，将返回错误信息

以下是 `strict` 模式下 tool 的定义样例：

```json
{
    "type": "function",
    "function": {
        "name": "get_weather",
        "strict": true,
        "description": "Get weather of a location, the user should supply a location first.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city and state, e.g. San Francisco, CA"
                }
            },
            "required": ["location"],
            "additionalProperties": false
        }
    }
}
```

***

### `strict` 模式支持的 JSON Schema 类型

- object
- string
- number
- integer
- boolean
- array
- enum
- anyOf

***

#### object 类型

object 定义一个包含键值对的深层结构，其中 properties 定义了对象中每个键（属性）的 schema。**每个 `object` 的所有属性均需设置为 `required`，且 `object` 中 `additionalProperties` 属性必须为 `false`**。

示例：

```json
{
    "type": "object",
    "properties": {
        "name": { "type": "string" },
        "age": { "type": "integer" }
    },
    "required": ["name", "age"],
    "additionalProperties": false
}
```

***

#### string 类型

- 支持的参数：
  - pattern：使用正则表达式来约束字符串的格式
  - format：使用预定义的常见格式进行校验，目前支持：
    - email：电子邮件地址
    - hostname：主机名
    - ipv4：IPv4 地址
    - ipv6：IPv6 地址
    - uuid：uuid
- 不支持的参数
  - minLength
  - maxLength

示例：

```json
{
    "type": "object",
    "properties": {
        "user_email": {
            "type": "string",
            "description": "The user's email address",
            "format": "email"
        },
        "zip_code": {
            "type": "string",
            "description": "Six digit postal code",
            "pattern": "^\\d{6}$"
        }
    }
}
```

***

#### number/integer 类型

- 支持的参数
  - const：固定数字为常数
  - default：数字的默认值
  - minimum：最小值
  - maximum：最大值
  - exclusiveMinimum：不小于
  - exclusiveMaximum：不大于
  - multipleOf：数字输出为这个值的倍数

示例：

```
{
    "type": "object",
    "properties": {
        "score": {
            "type": "integer",
            "description": "A number from 1-5, which represents your rating, the higher, the better",
            "minimum": 1,
            "maximum": 5
        }
    },
    "required": ["score"],
    "additionalProperties": false
}
```

***

#### array 类型

- 不支持的参数
  - minItems
  - maxItems

示例：

```json
{
    "type": "object",
    "properties": {
        "keywords": {
            "type": "array",
            "description": "Five keywords of the article, sorted by importance",
            "items": {
                "type": "string",
                "description": "A concise and accurate keyword or phrase."
            }
        }
    },
    "required": ["keywords"],
    "additionalProperties": false
}
```

***

#### enum

enum 可以确保输出是预期的几个选项之一，例如在订单状态的场景下，只能是有限几个状态之一。

样例：

```
{
    "type": "object",
    "properties": {
        "order_status": {
            "type": "string",
            "description": "Ordering status",
            "enum": ["pending", "processing", "shipped", "cancelled"]
        }
    }
}
```

***

#### anyOf

匹配所提供的多个 schema 中的任意一个，可以处理可能具有多种有效格式的字段，例如用户的账户可能是邮箱或者手机号中的一个：

```json
{
    "type": "object",
    "properties": {
    "account": {
        "anyOf": [
            { "type": "string", "format": "email", "description": "可以是电子邮件地址" },
            { "type": "string", "pattern": "^\\d{11}$", "description": "或11位手机号码" }
        ]
    }
  }
}
```

***

#### $ref 和 $def

可以使用 $def 定义模块，再用 $ref 引用以减少模式的重复和模块化，此外还可以单独使用 $ref 定义递归结构。

```json
{
    "type": "object",
    "properties": {
        "report_date": {
            "type": "string",
            "description": "The date when the report was published"
        },
        "authors": {
            "type": "array",
            "description": "The authors of the report",
            "items": {
                "$ref": "#/$def/author"
            }
        }
    },
    "required": ["report_date", "authors"],
    "additionalProperties": false,
    "$def": {
        "author": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "author's name"
                },
                "institution": {
                    "type": "string",
                    "description": "author's institution"
                },
                "email": {
                    "type": "string",
                    "format": "email",
                    "description": "author's email"
                }
            },
            "additionalProperties": false,
            "required": ["name", "institution", "email"]
        }
    }
}
```



# 上下文硬盘缓存

DeepSeek API 上下文硬盘缓存技术对所有用户默认开启，用户无需修改代码即可享用。

用户的每一个请求都会触发硬盘缓存的构建。若后续请求与之前的请求在前缀上存在重复，则重复部分只需要从缓存中拉取，计入“缓存命中”。

## 缓存落盘与命中规则

缓存命中的前提是相应前缀已被“落盘”（写入硬盘缓存）。受 Sliding Window Attention 机制的影响，缓存前缀的存取与判别与之前有所不同。每条缓存前缀是一个独立的完整单元。后续请求只有在完整匹配**缓存前缀单元**时，才能命中缓存。

### 缓存前缀落盘时机：

1. **请求结束位置落盘**：每次请求的**用户输入结束位置**与**模型输出结束位置**，会产生两个**缓存前缀单元**。后续请求若**完整**匹配了它们，则可命中。

2. **公共前缀检测落盘**：当系统检测到多次请求之间存在公共前缀时，会将该公共前缀作为一个独立的**缓存前缀单元**进行落盘。后续请求若**完整**复用了该**缓存前缀单元**，则可命中。

3. **按固定 token 间隔落盘**：在长输入或长输出中，系统会以一定的 token 数量为间隔，截取**缓存前缀单元**，避免长前缀因迟迟未达到结束位置而完全无法被缓存。

举例 1：用户第一轮请求内容为 `A + B`，第二轮请求内容为 `A + B + C`，则第二轮请求能完整匹配 `A + B` 这个**缓存前缀单元**，可以命中 `A + B` 的缓存。详见下文例一。

举例 2：用户第一轮请求的内容为 `A + B`，第二轮请求的内容为 `A + C`，则第二轮请求无法命中缓存，因为 `A + C` 不能完整匹配第一轮的**缓存前缀单元**（`A + B`）。但此时系统会识别到两轮请求存在公共前缀 `A`，并将 `A` 作为**缓存前缀单元**落盘。当第三轮请求 `A + D` 到来时，能完整匹配 `A` 这个**缓存前缀单元**，可以命中 `A` 的缓存。详见下文例二。

***

### 例一：多轮对话

**第一次请求**

```text
messages: [
    {"role": "system", "content": "你是一位乐于助人的助手"},
    {"role": "user", "content": "中国的首都是哪里？"}
]
```

**第二次请求**

```text
messages: [
    {"role": "system", "content": "你是一位乐于助人的助手"},
    {"role": "user", "content": "中国的首都是哪里？"},
    {"role": "assistant", "content": "中国的首都是北京。"},
    {"role": "user", "content": "美国的首都是哪里？"}
]
```

在上例中，第二次请求可以完整复用第一次请求的**缓存前缀单元**，这部分会计入“缓存命中”。

### 例二：长文本问答

**第一次请求**

```text
messages: [
    {"role": "system", "content": "你是一位资深的财报分析师..."},
    {"role": "user", "content": "<财报内容>\n\n请总结一下这份财报的关键信息。"}
]
```

**第二次请求**

```text
messages: [
    {"role": "system", "content": "你是一位资深的财报分析师..."},
    {"role": "user", "content": "<财报内容>\n\n请分析一下这份财报的盈利情况。"}
]
```

**第三次请求**

```text
messages: [
    {"role": "system", "content": "你是一位资深的财报分析师..."},
    {"role": "user", "content": "<财报内容>\n\n请分析一下公司收入与支出占比。"}
]
```

在上例中，前两次请求不会命中缓存。前两次请求完成后，系统会识别出 `system` 消息 + `user` 消息中的<财报内容>为**缓存前缀单元**，并进行落盘。在第三次请求中，由于完整匹配了前面落盘的**缓存前缀单元**，则可命中缓存。

***

## 查看缓存命中情况

在 DeepSeek API 的返回中，我们在 `usage` 字段中增加了两个字段，来反映请求的缓存命中情况：

1. `prompt_cache_hit_tokens`：本次请求的输入中，缓存命中的 tokens 数

2. `prompt_cache_miss_tokens`：本次请求的输入中，缓存未命中的 tokens 数

## 硬盘缓存与输出随机性

硬盘缓存只匹配到用户输入的前缀部分，输出仍然是通过计算推理得到的，仍然受到 temperature 等参数的影响，从而引入随机性。其输出效果与不使用硬盘缓存相同。

## 其它说明

1. 缓存系统是“尽力而为”，不保证 100% 缓存命中

2. 缓存构建耗时为秒级。缓存不再使用后会自动被清空，时间一般为几个小时到几天



# 图像理解

`deepseek-flash` 模型支持在文本之外输入图片，你可以让模型描述图片、识别截图中的文字、分析图表等。旧模型名 `deepseek-v4-flash-vision-exp` 仍可调用，但该模型已下线，其请求同样由最新的 Flash 模型承接。

支持的图片格式：**JPEG、PNG、GIF、WebP**。格式由文件实际内容判断，而非文件名或声明的 MIME 类型。

***

## 传入图片

共有三种方式向模型提供图片，均使用标准的 OpenAI 兼容对话补全格式，即 `content` 为一个块（block）数组，而非纯字符串。同样的三种方式也适用于 [Responses API](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md#image-input)，图片以 `input_image` 内容块承载。

### 1. Base64 编码图片（内联）

将图片编码后以 `data:` URL 的形式直接嵌入请求。这是本地文件最简单的方式。编码后的数据会计入 **48 MiB** 请求体大小限制（见 [限制](#limits)）。

```python
import base64
from openai import OpenAI

client = OpenAI(api_key="<DeepSeek API Key>", base_url="https://api.deepseek.com")

with open("image.jpg", "rb") as f:
    b64 = base64.b64encode(f.read()).decode("utf-8")

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "这张图片里有什么？"},
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/jpeg;base64,{b64}"},
                },
            ],
        },
    ],
)
print(response.choices[0].message.content)
```

```bash
curl https://api.deepseek.com/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <DeepSeek API Key>" \
  -d '{
    "model": "deepseek-flash",
    "messages": [
      {
        "role": "user",
        "content": [
          {"type": "text", "text": "这张图片里有什么？"},
          {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64,<BASE64_DATA>"}}
        ]
      }
    ]
  }'
```

### 2. 外部图片 URL

传入一个可公开访问的 `http(s)` 链接，模型会自动下载图片。URL 长度最多 **8192 个字符**，图片文件最大 **32 MiB**，且需在 **60 秒**内完成下载。如果链接超长，请改用 base64 data URL 或 Files API。

```python
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "描述一下这张图片。"},
                {
                    "type": "image_url",
                    "image_url": {"url": "https://example.com/image.jpg"},
                },
            ],
        },
    ],
)
print(response.choices[0].message.content)
```

### 3. 引用通过 Files API 上传的文件

通过 [Files API](https://api-docs.deepseek.com/zh-cn/guides/files_api.md) 上传一次图片，之后在请求中用其 `file_id` 引用。当你需要在多个请求中复用同一张图片，或图片会让请求体超过 48 MiB 内联限制时，这是最佳选择。与内联图片不同，通过 Files API `file_id` 引用的图片最大可达 64 MiB，且不受 32 MiB 单图检查限制。

使用 `file` 内容块，填入返回的 `file_id`（形如 `file-api-...`）：

```python
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "这张图片里有什么？"},
                {"type": "file", "file_id": "file-api-xxxxxxxxxxxxxxxx"},
            ],
        },
    ],
)
print(response.choices[0].message.content)
```

此外，`file` 块也可以通过 `file_data` 以 base64 形式内联携带图片（`file_data` 与 `file_id` 二者互斥）：

```json
{
  "type": "file",
  "file_data": "data:image/jpeg;base64,<BASE64_DATA>",
  "filename": "image.jpg"
}
```

***

## 细节级别（Detail Level）

对于 `image_url` 输入，你可以选填 `detail` 字段来控制图片的处理方式：

| 取值         | 行为                                        |
| ---------- | ----------------------------------------- |
| `low`      | 推理前将图片缩放到 512×512。当不需要精细视觉细节时更快、更省 token。 |
| `high`     | 保留原图。（为兼容性提供，等价于 `original`。）             |
| `original` | 保留原图。                                     |
| `auto`     | 自动选择。当前等价于 `original`。                    |

```json
{
  "type": "image_url",
  "image_url": {"url": "https://example.com/image.jpg", "detail": "low"}
}
```

***

## 何时使用 Files API

内联图片（base64 或 `file_data`）会计入 **48 MiB** 的请求体大小限制。以下情况建议使用 [Files API](https://api-docs.deepseek.com/zh-cn/guides/files_api.md)：

- 单个请求会超过请求体大小限制。
- 图片超过 32 MiB（只有通过 Files API 才能使用）。
- 你在多个请求中引用同一张图片，希望避免每次重复上传。

***

<a id="token-usage"></a>

## Token 用量

图片会根据其尺寸换算成 token，并与文本 token 一起计费。

在进入模型前，每张图片都会被自动缩放：

- 总像素小于约 544×544 的图片会被保持长宽比放大；
- 更大的图片会被保持长宽比缩小，缩小后的总像素约相当于 **1300×1300** 的图片。

因此，每张图片消耗的 token 数存在上限（**1024** 个）：例如 2000×2000 和 5000×5000 的图片，经缩放后消耗的 token 数是相同的。单个请求包含多张图片时，每张图片独立按同一规则计算，不存在额外的计算方式。

如需估算具体尺寸图片的 token 消耗，请使用 [Token 与用量计算](https://api-docs.deepseek.com/zh-cn/quick_start/token_usage.md) 页面的图片 Token 计算器。

***

<a id="limits"></a>

## 限制

| 限制项                             | 数值                                                 |
| ------------------------------- | -------------------------------------------------- |
| 支持的格式                           | JPEG、PNG、GIF、WebP                                  |
| 外部 URL 长度                       | 8192 个字符                                           |
| 请求体大小                           | 48 MiB                                             |
| 单张图片文件大小上限（base64 / 外部 URL）     | 32 MiB                                             |
| 单张图片文件大小上限（Files API `file_id`） | 64 MiB                                             |
| 单个请求最大图片数                       | 600                                                |
| 单个请求图片总大小                       | 不含 `file_id` 图片最多 64 MiB；包含 `file_id` 图片最高 200 MiB |
| 图片最大尺寸                          | 单边最长 8192 像素；单个请求包含 15 张及以上图片时，降为单边最长 4096 像素      |

Files API 上传文件的存储与上传配额见 [Files API：限制](https://api-docs.deepseek.com/zh-cn/guides/files_api.md#limits)。

***

## 使用限制

- 图片可以出现在 `user`、`system` 和 `tool` 消息中。`assistant` 消息携带图片会返回 `400` 错误。

开启 [模型内容安全](https://api-docs.deepseek.com/zh-cn/guides/safety.md) 后，送入模型的图片会经过审核。图片未通过审核时，响应以拒答结束，并指出是哪些图片，见 [处理拒答](https://api-docs.deepseek.com/zh-cn/guides/safety.md#handling-refusals)。

***

## 在 Anthropic API 中使用图片

除了上面的 OpenAI 兼容端点，你也可以通过 Anthropic 兼容的 `/messages` 端点发送图片（`base_url` 为 `https://api.deepseek.com/anthropic`）。基础配置请参考 [Anthropic API](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md)。

区别在于图片内容块的结构。Anthropic 不使用 `image_url`，而是使用 `image` 块，其 `source` 对象的 `type` 为 `base64`、`url` 或 `file` 之一：

```python
import anthropic

client = anthropic.Anthropic()  # ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic

message = client.messages.create(
    model="deepseek-flash",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "这张图片里有什么？"},
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/jpeg",
                        "data": "<BASE64_DATA>",
                    },
                },
            ],
        },
    ],
)
print(message.content)
```

三种 `source` 变体与上面的 OpenAI 方式一一对应：

| `source.type` | 对应的 OpenAI 方式       | 说明                                                                       |
| ------------- | ------------------- | ------------------------------------------------------------------------ |
| `base64`      | Base64 编码图片         | 需要 `media_type` 字段（`image/jpeg`、`image/png`、`image/gif` 或 `image/webp`）。 |
| `url`         | 外部图片 URL            | 最多 8192 个字符。                                                             |
| `file`        | Files API `file_id` | 需要请求头 `anthropic-beta: files-api-2025-04-14`。                            |

***

<a id="responses-api"></a>

## 在 Responses API 中使用图片

`deepseek-flash` 模型同样支持通过 OpenAI 兼容的 [Responses API](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md#image-input) 传入图片。三种传入方式（base64 data URL、外部 `http(s)` URL、Files API `file_id`）与[限制](#limits)均与上文一致，只有内容块的结构不同——图片以 `input_image` 内容块承载，可出现在 `user` / `developer` 消息或 `function_call_output` / `custom_tool_call_output` item 的 `output` 中：

```python
response = client.responses.create(
    model="deepseek-flash",
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "这张图片里有什么？"},
                {"type": "input_image", "image_url": "https://example.com/image.jpg", "detail": "low"},
            ],
        },
    ],
)
print(response.output_text)
```

`input_image` 内容块支持 `detail` 字段，语义与上文一致（`low` / `high` / `original` / `auto`）。通过 `file_id` 传图时 `detail` 被忽略；`image_url` 与 `file_id` 互斥。

字段语义、使用限制（`assistant` 消息中的图片会返回 `400` 错误）以及工具输出中的图片，请参阅 [Responses API 指南](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md#image-input)。



# Files API

Files API 让你上传文件，之后通过 `file_id` 引用。可以上传两类文件：

- **图片**：JPEG、PNG、GIF、WebP，格式由文件实际内容判断。引用方式见 [图像理解](https://api-docs.deepseek.com/zh-cn/guides/vision.md)。
- **文档**：PDF、Word、PowerPoint、Excel、电子书与纯文本。引用方式见 [文件解析](https://api-docs.deepseek.com/zh-cn/guides/document_parsing.md)。

上传的文件与 `deepseek-flash` 模型配合使用。

***

## 上传文件

以 `multipart/form-data` 请求调用 `POST /files` 上传文件。单个文件的大小上限取决于文件类型：图片 **64 MiB**，PDF、Word、PowerPoint 等文档 **100 MiB**，纯文本、表格与电子书 **32 MiB**。上传时限同样取决于文件类型：PDF、Word、PowerPoint 等文档需在 **120 秒**内上传完成，其他文件需在 **10 分钟**内上传完成。

表单字段：

| 字段                       | 是否必填 | 说明                                                                            |
| ------------------------ | ---- | ----------------------------------------------------------------------------- |
| `file`                   | 是    | 要上传的文件。可上传的文件类型取决于 `purpose`，见下表。                                             |
| `purpose`                | 是    | 文件的用途。取值见下表。                                                                  |
| `expires_after[anchor]`  | 否    | 若提供，必须为 `created_at`。需与 `expires_after[seconds]` 一起使用。                        |
| `expires_after[seconds]` | 否    | 有效期（秒），取值在 `3600` 到 `2592000` 之间（1 小时到 30 天）。不传这两个 `expires_after` 字段则文件永久有效。 |

| `purpose`                 | 文件                                                                           | 用途                                                                                                                                                                      |
| ------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `user_data`               | 图片（JPEG、PNG、GIF、WebP）；纯文本（txt、md、csv、json、代码文件等）；表格（XLSX、XLS）与电子书（EPUB、MOBI） | 在对话请求中引用图片，见 [图像理解](https://api-docs.deepseek.com/zh-cn/guides/vision.md)。纯文本、表格与电子书见 [文件解析](https://api-docs.deepseek.com/zh-cn/guides/document_parsing.md#text-files) |
| `text_recognition`        | PDF、Word（DOC、DOCX）、PowerPoint（PPT、PPTX），以及 PNG、JPEG、WebP、GIF、BMP、TIFF 等图片    | 只解析文字，文档里的图不交给模型，见 [文件解析](https://api-docs.deepseek.com/zh-cn/guides/document_parsing.md)                                                                               |
| `rich_layout_recognition` | 同上                                                                           | 图文混排解析：文字和文档里的图一起交给模型，见 [文件解析](https://api-docs.deepseek.com/zh-cn/guides/document_parsing.md)                                                                          |

上传文档时，`purpose` 须放在 `file` 字段之前。以 `user_data` 上传 PDF、Word、PowerPoint 文件会返回 `400`。

```python
from openai import OpenAI

client = OpenAI(api_key="<DeepSeek API Key>", base_url="https://api.deepseek.com")

with open("image.jpg", "rb") as f:
    uploaded = client.files.create(file=f, purpose="user_data")

print(uploaded.id)  # file-api-xxxxxxxxxxxxxxxx
```

```bash
curl https://api.deepseek.com/files \
  -H "Authorization: Bearer <DeepSeek API Key>" \
  -F purpose="user_data" \
  -F file="@image.jpg"
```

响应描述了已存储的文件：

```json
{
  "id": "file-api-xxxxxxxxxxxxxxxx",
  "object": "file",
  "bytes": 102400,
  "created_at": 1700000000,
  "filename": "image.jpg",
  "purpose": "user_data",
  "expires_at": 1700003600
}
```

只有在上传时设置了有效期，`expires_at` 才会出现。

***

## 列出文件

```python
files = client.files.list()
for f in files.data:
    print(f.id, f.filename)
```

```bash
curl https://api.deepseek.com/files \
  -H "Authorization: Bearer <DeepSeek API Key>"
```

查询参数：

| 参数        | 说明                                                                |
| --------- | ----------------------------------------------------------------- |
| `after`   | 用于分页的 `file_id` 游标；返回此文件之后的文件。                                    |
| `limit`   | 返回的文件数量，取值在 `1` 到 `1000` 之间。                                      |
| `order`   | 按创建时间排序：`asc`（默认）或 `desc`。                                        |
| `purpose` | 按用途过滤。`user_data`、`text_recognition` 或 `rich_layout_recognition`。 |

响应为分页列表：

```json
{
  "object": "list",
  "data": [
    {
      "id": "file-api-xxxxxxxxxxxxxxxx",
      "object": "file",
      "bytes": 102400,
      "created_at": 1700000000,
      "filename": "image.jpg",
      "purpose": "user_data"
    }
  ],
  "first_id": "file-api-xxxxxxxxxxxxxxxx",
  "last_id": "file-api-xxxxxxxxxxxxxxxx",
  "has_more": false
}
```

***

## 查询文件信息

```python
info = client.files.retrieve("file-api-xxxxxxxxxxxxxxxx")
print(info.filename, info.bytes)
```

```bash
curl https://api.deepseek.com/files/file-api-xxxxxxxxxxxxxxxx \
  -H "Authorization: Bearer <DeepSeek API Key>"
```

***

## 删除文件

```python
client.files.delete("file-api-xxxxxxxxxxxxxxxx")
```

```bash
curl -X DELETE https://api.deepseek.com/files/file-api-xxxxxxxxxxxxxxxx \
  -H "Authorization: Bearer <DeepSeek API Key>"
```

```json
{
  "id": "file-api-xxxxxxxxxxxxxxxx",
  "object": "file",
  "deleted": true
}
```

***

## 在对话请求中使用已上传的文件

使用 `file` 内容块引用返回的 `file_id`：

```python
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "这张图片里有什么？"},
                {"type": "file", "file_id": "file-api-xxxxxxxxxxxxxxxx"},
            ],
        },
    ],
)
print(response.choices[0].message.content)
```

文件归属于你的账号：同一账号下的所有 API key 共享文件，且可被任一 API 家族引用。注意：通过 Anthropic 兼容 `/messages` 端点引用文件时需携带 `anthropic-beta: files-api-2025-04-14` 请求头。

与内联（base64）图片不同，通过 `file_id` 引用的文件不受 32 MiB 单图限制，请求中单张最大 64 MiB。

`file` 块也可以通过 `file_data` 以 base64 形式内联携带图片，替代 `file_id`（二者互斥）。使用 `file_data` 时还可设置 `filename`；`filename` 不能与 `file_id` 同时出现。

***

<a id="documents"></a>

## 文档

上传 PDF、Word、PowerPoint 等文档时，需要把 `purpose` 设为 `text_recognition` 或 `rich_layout_recognition`。表单中的 `purpose` 字段必须写在 `file` 字段之前。

- 文件在上传过程中完成解析，解析成功后才返回文件对象，因此拿到的 `file_id` 都已可用。
- 这样上传的文档不能当作图片使用。在对话请求中引用文档的方式见 [文件解析](https://api-docs.deepseek.com/zh-cn/guides/document_parsing.md#document-qa)。
- 上传的原始文件和解析结果都不支持下载。

限制、错误与计费见 [文件解析](https://api-docs.deepseek.com/zh-cn/guides/document_parsing.md)。

***

<a id="anthropic-compatible-files-api"></a>

## Anthropic 兼容 Files API

同样的文件操作也可通过 Anthropic 兼容端点使用，`base_url` 为 `https://api.deepseek.com/anthropic`。所有请求**必须**带请求头 `anthropic-beta: files-api-2025-04-14`。

端点位于 `/anthropic/v1/` 路径下：Anthropic SDK 设置上述 base URL 时会自动补上 `/v1`；直接用 curl 等裸 HTTP 客户端时需要写完整路径。

这些端点（`POST /anthropic/v1/files`、`GET /anthropic/v1/files`、`GET /anthropic/v1/files/{file_id}`、`DELETE /anthropic/v1/files/{file_id}`）遵循 Anthropic Files API 的形态，与上文 OpenAI 兼容版本存在差异：

|                        | OpenAI 兼容      | Anthropic 兼容                           |
| ---------------------- | -------------- | -------------------------------------- |
| 列表分页                   | `after`        | `after_id` / `before_id`（互斥）           |
| 列表 `limit`             | 1–1000，默认 1000 | 1–1000，默认 20                           |
| 列表 `order` / `purpose` | 支持             | 不支持                                    |
| 列表顶层 `object`          | `"list"`       | 无                                      |
| 文件对象大小字段               | `bytes`        | `size_bytes`                           |
| 文件对象类型字段               | `object`       | `type`                                 |
| `created_at`           | Unix 时间戳（秒）    | RFC 3339 字符串                           |
| 必需请求头                  | 无              | `anthropic-beta: files-api-2025-04-14` |

Anthropic 兼容端点返回的文件对象形如：

```json
{
  "id": "file-api-xxxxxxxxxxxxxxxx",
  "type": "file",
  "size_bytes": 102400,
  "created_at": "2026-01-01T00:00:00+00:00",
  "filename": "image.jpg",
  "mime_type": "image/jpeg"
}
```

使用 `after_id` / `before_id` 游标列出文件：

```bash
curl "https://api.deepseek.com/anthropic/v1/files?limit=20" \
  -H "x-api-key: <DeepSeek API Key>" \
  -H "anthropic-beta: files-api-2025-04-14"
```

```json
{
  "data": [
    {
      "id": "file-api-xxxxxxxxxxxxxxxx",
      "type": "file",
      "size_bytes": 102400,
      "created_at": "2026-01-01T00:00:00+00:00",
      "filename": "image.jpg",
      "mime_type": "image/jpeg"
    }
  ],
  "first_id": "file-api-xxxxxxxxxxxxxxxx",
  "last_id": "file-api-xxxxxxxxxxxxxxxx",
  "has_more": false
}
```

删除文件返回 `{ "id": "...", "type": "file_deleted" }`。

Anthropic 兼容接口的 `purpose` 字段是可选的，不传时按 `user_data` 处理。要上传 PDF、Word、PowerPoint 等文档，需要在 `file` 字段之前传入 `purpose`，取值为 `text_recognition` 或 `rich_layout_recognition`。

***

<a id="limits"></a>

## 限制

| 限制项        | 数值                                                          |
| ---------- | ----------------------------------------------------------- |
| 支持的格式      | 图片：JPEG、PNG、GIF、WebP。其他文件见上文的 `purpose` 表格                  |
| 单个上传文件大小上限 | 图片 64 MiB；PDF、Word、PowerPoint 等文档 100 MiB；纯文本、表格与电子书 32 MiB |
| 文件名最大长度    | 512 字节                                                      |
| 单用户最大存储空间  | 25 GiB                                                      |
| 单用户最大存储文件数 | 10000                                                       |
| 文件有效期范围    | 1 小时到 30 天，或不传 `expires_after` 永久有效                         |
