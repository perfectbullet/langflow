# Chat Completions API

根据输入的上下文，来让模型补全对话内容。

## 接口

```http
POST /chat/completions
```

operationId: `createChatCompletion`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 请求体

**必填**

### application/json

- 引用: [CreateChatCompletionRequest](#schema-create-chat-completion-request) (`#/components/schemas/CreateChatCompletionRequest`)

## 响应

### 200 (No streaming)

OK, 返回一个 `chat completion` 对象。

#### application/json

- 引用: [CreateChatCompletionResponse](#schema-create-chat-completion-response) (`#/components/schemas/CreateChatCompletionResponse`)

**示例**

```json
{
  "id": "88beaa90-17fd-45fc-939c-2ef75e2d913c",
  "object": "chat.completion",
  "created": 1793084842,
  "model": "deepseek-flash",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "Hello! 👋 How can I help you today?"
      },
      "logprobs": null,
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 7,
    "completion_tokens": 11,
    "total_tokens": 18,
    "prompt_tokens_details": {
      "cached_tokens": 0
    },
    "prompt_cache_hit_tokens": 0,
    "prompt_cache_miss_tokens": 7
  },
  "system_fingerprint": "e72d3c7f663d3e1383b00b3884cb4501"
}
```

### 200 (Streaming)

OK, 返回包含一系列 `chat completion chunk` 对象的流式输出。

#### text/event-stream

- `type`: `array`

- **数组元素**

  - 引用: [CreateChatCompletionStreamResponse](#schema-create-chat-completion-stream-response) (`#/components/schemas/CreateChatCompletionStreamResponse`)

**示例**

```
data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"role":"assistant","content":""},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":"Hello"},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":"!"},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":" 👋"},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":" How"},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":" can"},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":" I"},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":" help"},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":" you"},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":" today"},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":"?"},"logprobs":null,"finish_reason":null}],"usage":null}

data: {"id":"071f229d-daa0-4557-a580-106a22e8df73","object":"chat.completion.chunk","created":1793084907,"model":"deepseek-flash","system_fingerprint":"e72d3c7f663d3e1383b00b3884cb4501","choices":[{"index":0,"delta":{"content":""},"logprobs":null,"finish_reason":"stop"}],"usage":{"prompt_tokens":7,"completion_tokens":11,"total_tokens":18,"prompt_tokens_details":{"cached_tokens":0},"prompt_cache_hit_tokens":0,"prompt_cache_miss_tokens":7}}

data: [DONE]
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
curl --silent --show-error --max-time 60 "https://api.deepseek.com/chat/completions" \
  --header "Authorization: Bearer ${DEEPSEEK_API_KEY}" \
  --header "Content-Type: application/json" \
  --data '{
  "model": "deepseek-flash",
  "messages": [
    {
      "role": "user",
      "content": "Say hello."
    }
  ],
  "max_tokens": 32,
  "temperature": 0,
  "thinking": {
    "type": "disabled"
  },
  "stream": false
}'
```

### Python — OpenAI SDK

```python
# Set DEEPSEEK_API_KEY to your API key before running this example.
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
    timeout=60.0,
)

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[{"role": "user", "content": "Say hello."}],
    max_tokens=32,
    temperature=0,
    stream=False,
    extra_body={"thinking": {"type": "disabled"}},
)
print(response.model_dump_json(indent=2))
```

## 引用的数据结构

### schema-create-chat-completion-request

**CreateChatCompletionRequest** — `#/components/schemas/CreateChatCompletionRequest`

- `type`: `object`

- `required`: `["model","messages"]`

- **字段**

  - **`messages`** (必填)

    对话的消息列表。

    - `type`: `array`

    - `minItems`: `1`

    - **数组元素**

      - 引用: [ChatCompletionRequestMessage](#schema-chat-completion-request-message) (`#/components/schemas/ChatCompletionRequestMessage`)

    **示例**

    ```json
    [
      {
        "content": "You are a helpful assistant",
        "role": "system"
      },
      {
        "content": "Hi",
        "role": "user"
      }
    ]
    ```

  - **`model`** (必填)

    使用的模型的 ID。请使用 `deepseek-flash` 或 `deepseek-v4-pro`。

    - `type`: `string`

    - `enum`: `["deepseek-flash","deepseek-v4-pro"]`

    **示例**

    ```json
    "deepseek-flash"
    ```

  - **`thinking`** (可选)

    控制思考模式与非思考模式的转换。省略 `thinking` 或传 `null` 时，模式由 `reasoning_effort` 决定；如果 `reasoning_effort` 也未提供，则默认开启思考模式。提供此对象时，`type` 必填，其模式设置优先于 `reasoning_effort`。

    - `type`: `object`

    - `nullable`: `true`

    - `required`: `["type"]`

    - **字段**

      - **`type`** (必填)

        如果设为 `enabled`，则使用思考模式。如果设为 `disabled`，则使用非思考模式

        - `type`: `string`

        - `enum`: `["enabled","disabled"]`

  - **`reasoning_effort`** (可选)

    控制思考模式开关与思考强度。`none` 关闭思考模式；`low` / `high` / `max` 开启思考模式。默认强度为 `high`。出于兼容考虑，`minimal` 映射为 `low`，`medium` / `xhigh` 映射为 `high`。

    - `type`: `string`

    - `enum`: `["none","low","high","max"]`

  - **`max_tokens`** (可选)

    限制一次请求中模型生成 completion 的最大 token 数。取值范围为 1 到 384K（393216）。未设置时，非思考模式默认 8K，思考模式默认 64K（`reasoning_effort` 为 `max` 时为 128K）。输入 token 和输出 token 的总长度受模型的上下文长度的限制。详见[模型 & 价格](https://api-docs.deepseek.com/zh-cn/quick_start/pricing.md)。

    - `exclusiveMinimum`: `true`

    - `type`: `integer`

    - `nullable`: `true`

    **示例**

    ```json
    4096
    ```

  - **`response_format`** (可选)

    一个 object，指定模型必须输出的格式。省略或传 `null` 时使用普通文本；提供此对象时，`type` 必填。

    设置为 { "type": "json\_object" } 以启用 JSON 模式，该模式保证模型生成的消息是有效的 JSON。

    **注意:** 使用 JSON 模式时，你还必须通过系统或用户消息指示模型生成 JSON。如果模型的输出无法被识别为 JSON，API 会将其中的非 JSON 内容替换为空格（`U+0020`），因此返回的消息内容可能仅包含空格（看起来为空，此时 finish\_reason 仍可能是 stop）。此外，如果 finish\_reason="length"，这表示生成超过了 max\_tokens 或对话超过了最大上下文长度，消息内容可能会被部分截断。

    - `type`: `object`

    - `nullable`: `true`

    - `required`: `["type"]`

    - **字段**

      - **`type`** (必填)

        必须是 `text` 或 `json_object`。

        - `type`: `string`

        - `enum`: `["text","json_object"]`

        **示例**

        ```json
        "text"
        ```

  - **`stop`** (可选)

    一个 string 或最多包含 16 个 string 的 list，在遇到这些词时，API 将停止生成更多的 token。每个 string 不能为空，且不能超过 512 字节（UTF-8 编码）。

    - `nullable`: `true`

    - `default`: `null`

    - **oneOf**

      - oneOf 1

        - title: `Single stop sequence`

        - `type`: `string`

        - `nullable`: `true`

        **示例**

        ```json
        null
        ```

      - oneOf 2

        - title: `Stop sequence list`

        - `type`: `array`

        - `minItems`: `1`

        - `maxItems`: `16`

        - **数组元素**

          - `type`: `string`

  - **`stream`** (可选)

    如果设置为 `true`，将会以 SSE（server-sent events）的形式以流式发送消息增量。消息流以 `data: [DONE]` 结尾。

    - `type`: `boolean`

    - `nullable`: `true`

    - `default`: `false`

  - **`stream_options`** (可选)

    - 引用: [ChatCompletionStreamOptions](#schema-chat-completion-stream-options) (`#/components/schemas/ChatCompletionStreamOptions`)

  - **`temperature`** (可选)

    采样温度，介于 0 和 2 之间。更高的值，如 0.8，会使输出更随机，而更低的值，如 0.2，会使其更加集中和确定。 我们通常建议可以更改这个值或者更改 `top_p`，但不建议同时对两者进行修改。思考模式下不生效。

    - `type`: `number`

    - `minimum`: `0`

    - `maximum`: `2`

    - `default`: `1`

    - `nullable`: `true`

    **示例**

    ```json
    1
    ```

  - **`top_p`** (可选)

    作为调节采样温度的替代方案，模型会考虑前 `top_p` 概率的 token 的结果。所以 0.1 就意味着只有包括在最高 10% 概率中的 token 会被考虑。取值必须大于 0 且不超过 1。我们通常建议修改这个值或者更改 `temperature`，但不建议同时对两者进行修改。实际生效值取决于模型和模式：

    - `deepseek-flash`：思考模式下默认值为 1.0，低于 0.95 的取值会按 0.95 处理；非思考模式下恒为 1.0，传入的值会被忽略。

    - `deepseek-v4-pro`：思考模式下，启用工具调用时恒为 0.95，否则恒为 1.0，传入的值会被忽略。即使提供了 `tools`，将 `tool_choice` 设为 `none` 也会关闭工具调用。非思考模式下使用传入的值，默认值为 1.0。

    - `type`: `number`

    - `minimum`: `0`

    - `exclusiveMinimum`: `true`

    - `maximum`: `1`

    - `nullable`: `true`

    **示例**

    ```json
    1
    ```

  - **`tools`** (可选)

    模型可能会调用的 tool 的列表：function，以及联网工具 `deepseek_web_search` 与 `deepseek_read_url`（见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#chat-completions-api)）。使用 function 来提供以 JSON 作为输入参数的 function 列表。tool 名称必须唯一。

    - `type`: `array`

    - `nullable`: `true`

    - **数组元素**

      - **oneOf**

        - oneOf 1

          - 引用: [ChatCompletionTool](#schema-chat-completion-tool) (`#/components/schemas/ChatCompletionTool`)

        - oneOf 2

          - 引用: [ChatCompletionDeepSeekWebSearchTool](#schema-chat-completion-deep-seek-web-search-tool) (`#/components/schemas/ChatCompletionDeepSeekWebSearchTool`)

        - oneOf 3

          - 引用: [ChatCompletionDeepSeekReadUrlTool](#schema-chat-completion-deep-seek-read-url-tool) (`#/components/schemas/ChatCompletionDeepSeekReadUrlTool`)

    **示例**

    ```json
    null
    ```

  - **`tool_choice`** (可选)

    - 引用: [ChatCompletionToolChoiceOption](#schema-chat-completion-tool-choice-option) (`#/components/schemas/ChatCompletionToolChoiceOption`)

  - **`safety_check`** (可选)

    DeepSeek 扩展字段。`level` 设为 `high` 时开启基础风控，审核模型的输入与输出。详见 [模型内容安全指南](https://api-docs.deepseek.com/zh-cn/guides/safety.md)。

    - `type`: `object`

    - `nullable`: `true`

    - `required`: `["level"]`

    - **字段**

      - **`level`** (必填)

        `high`：开启基础风控。`low`：默认检查，与不传 `safety_check` 相同。

        - `type`: `string`

        - `enum`: `["low","high"]`

  - **`title`** (可选)

    DeepSeek 扩展字段。传入 `{"enabled": true}`，响应会带上简短的会话标题。详见 [会话标题指南](https://api-docs.deepseek.com/zh-cn/guides/conversation_title.md)。

    - `type`: `object`

    - `nullable`: `true`

    - `required`: `["enabled"]`

    - **字段**

      - **`enabled`** (必填)

        是否返回会话标题。

        - `type`: `boolean`

  - **`logprobs`** (可选)

    是否返回所输出 token 的对数概率。如果为 `true`，则在 `message` 的 `content` 中返回每个输出 token 的对数概率。

    - `type`: `boolean`

    - `default`: `false`

    - `nullable`: `true`

  - **`top_logprobs`** (可选)

    一个介于 0 到 20 之间的整数 N，指定每个输出位置返回输出概率 top N 的 token，且返回这些 token 的对数概率。指定此参数时，logprobs 必须为 `true`。

    - `type`: `integer`

    - `minimum`: `0`

    - `maximum`: `20`

    - `nullable`: `true`

    - `default`: `null`

    **示例**

    ```json
    null
    ```

  - **`user_id`** (可选)

    您自定义的 user\_id。建议仅使用英文字母、数字、下划线（`_`）和连字符（`-`）。UTF-8 编码后不得超过 512 字节。请不要在 user\_id 中包含用户隐私信息。

    - user\_id 可用于区分您业务侧的用户身份，以帮助我们进行内容安全处理。

    - user\_id 可用于 KVCache 缓存隔离，以进行隐私管理。

    - user\_id 可用于我们对您业务侧用户进行调度隔离。

    - 关于 user\_id 参数更详细的描述，请参考[限速与隔离](https://api-docs.deepseek.com/zh-cn/quick_start/rate_limit.md)

    * `nullable`: `true`

  - **`frequency_penalty`** (可选)

    该参数已不再支持。传入该参数将不会产生任何效果。

    - `deprecated`: `true`

  - **`presence_penalty`** (可选)

    该参数已不再支持。传入该参数将不会产生任何效果。

    - `deprecated`: `true`

### schema-create-chat-completion-response

**CreateChatCompletionResponse** — `#/components/schemas/CreateChatCompletionResponse`

Represents a chat completion response returned by model, based on the provided input.

- `type`: `object`

- `required`: `["choices","created","id","model","system_fingerprint","object"]`

- **字段**

  - **`id`** (必填)

    该对话的唯一标识符。

    - `type`: `string`

  - **`choices`** (必填)

    模型生成的 completion 的选择列表。

    - `type`: `array`

    - **数组元素**

      - `type`: `object`

      - `required`: `["finish_reason","index","message","logprobs"]`

      - **字段**

        - **`finish_reason`** (必填)

          模型停止生成 token 的原因。

          `stop`：模型自然停止生成，或遇到 `stop` 序列中列出的字符串。

          `length` ：输出长度达到了模型上下文长度限制，或达到了 `max_tokens` 的限制。

          `content_filter`：输出内容因触发过滤策略而被过滤。

          `tool_calls`：模型进行了工具调用。

          `insufficient_system_resource`：系统推理资源不足，生成被打断。

          `aborted`：生成过程被中断。

          - `type`: `string`

          - `enum`: `["stop","length","content_filter","tool_calls","insufficient_system_resource","aborted"]`

        - **`index`** (必填)

          该 completion 在模型生成的 completion 的选择列表中的索引。

          - `type`: `integer`

        - **`message`** (必填)

          - 引用: [ChatCompletionResponseMessage](#schema-chat-completion-response-message) (`#/components/schemas/ChatCompletionResponseMessage`)

        - **`logprobs`** (必填)

          该 choice 的对数概率信息。

          - `type`: `object`

          - `nullable`: `true`

          - `required`: `["content"]`

          - **字段**

            - **`content`** (必填)

              一个包含输出 token 对数概率信息的列表。

              - `type`: `array`

              - `nullable`: `true`

              - **数组元素**

                - 引用: [ChatCompletionTokenLogprob](#schema-chat-completion-token-logprob) (`#/components/schemas/ChatCompletionTokenLogprob`)

            - **`reasoning_content`** (可选)

              一个包含输出 token 对数概率信息的列表。

              - `type`: `array`

              - `nullable`: `true`

              - **数组元素**

                - 引用: [ChatCompletionTokenLogprob](#schema-chat-completion-token-logprob) (`#/components/schemas/ChatCompletionTokenLogprob`)

  - **`created`** (必填)

    创建聊天完成时的 Unix 时间戳（以秒为单位）。

    - `type`: `integer`

  - **`model`** (必填)

    生成该 completion 的模型名。

    - `type`: `string`

  - **`system_fingerprint`** (必填)

    This fingerprint represents the backend configuration that the model runs with.

    - `type`: `string`

  - **`object`** (必填)

    对象的类型, 其值为 `chat.completion`。

    - `type`: `string`

    - `enum`: `["chat.completion"]`

  - **`usage`** (可选)

    - 引用: [CompletionUsage](#schema-completion-usage) (`#/components/schemas/CompletionUsage`)

### schema-create-chat-completion-stream-response

**CreateChatCompletionStreamResponse** — `#/components/schemas/CreateChatCompletionStreamResponse`

基于提供的输入，由模型返回的对话补全响应的流式输出。

- `type`: `object`

- `required`: `["choices","created","id","model","system_fingerprint","object"]`

- **字段**

  - **`id`** (必填)

    该对话的唯一标识符。

    - `type`: `string`

  - **`choices`** (必填)

    模型生成的 completion 的选择列表。

    - `type`: `array`

    - **数组元素**

      - `type`: `object`

      - `required`: `["delta","finish_reason","index"]`

      - **字段**

        - **`delta`** (必填)

          - 引用: [ChatCompletionStreamResponseDelta](#schema-chat-completion-stream-response-delta) (`#/components/schemas/ChatCompletionStreamResponseDelta`)

        - **`server_tool_event`** (可选)

          DeepSeek 扩展字段，使用联网工具时返回。服务端工具调用的进度，每个 chunk 最多携带一个事件。详见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#chat-completions-api)。

          - `type`: `object`

        - **`logprobs`** (可选)

          该 choice 的对数概率信息。

          - `type`: `object`

          - `nullable`: `true`

          - `required`: `["content"]`

          - **字段**

            - **`content`** (必填)

              一个包含输出 token 对数概率信息的列表。

              - `type`: `array`

              - `nullable`: `true`

              - **数组元素**

                - 引用: [ChatCompletionTokenLogprob](#schema-chat-completion-token-logprob) (`#/components/schemas/ChatCompletionTokenLogprob`)

            - **`reasoning_content`** (可选)

              一个包含输出 token 对数概率信息的列表。

              - `type`: `array`

              - `nullable`: `true`

              - **数组元素**

                - 引用: [ChatCompletionTokenLogprob](#schema-chat-completion-token-logprob) (`#/components/schemas/ChatCompletionTokenLogprob`)

        - **`finish_reason`** (必填)

          模型停止生成 token 的原因。

          `stop`：模型自然停止生成，或遇到 `stop` 序列中列出的字符串。

          `length` ：输出长度达到了模型上下文长度限制，或达到了 `max_tokens` 的限制。

          `content_filter`：输出内容因触发过滤策略而被过滤。

          `tool_calls`：模型进行了工具调用。

          `insufficient_system_resource`: 由于后端推理资源受限，请求被打断。

          `aborted`：生成过程被中断。

          - `type`: `string`

          - `enum`: `["stop","length","content_filter","tool_calls","insufficient_system_resource","aborted"]`

          - `nullable`: `true`

        - **`index`** (必填)

          该 completion 在模型生成的 completion 的选择列表中的索引。

          - `type`: `integer`

  - **`created`** (必填)

    创建聊天完成时的 Unix 时间戳（以秒为单位）。流式响应的每个 chunk 的时间戳相同。

    - `type`: `integer`

  - **`model`** (必填)

    生成该 completion 的模型名。

    - `type`: `string`

  - **`system_fingerprint`** (必填)

    This fingerprint represents the backend configuration that the model runs with.

    - `type`: `string`

  - **`object`** (必填)

    对象的类型, 其值为 `chat.completion.chunk`。

    - `type`: `string`

    - `enum`: `["chat.completion.chunk"]`

### schema-chat-completion-request-message

**ChatCompletionRequestMessage** — `#/components/schemas/ChatCompletionRequestMessage`

- **oneOf**

  - oneOf 1

    - 引用: [ChatCompletionRequestSystemMessage](#schema-chat-completion-request-system-message) (`#/components/schemas/ChatCompletionRequestSystemMessage`)

  - oneOf 2

    - 引用: [ChatCompletionRequestUserMessage](#schema-chat-completion-request-user-message) (`#/components/schemas/ChatCompletionRequestUserMessage`)

  - oneOf 3

    - 引用: [ChatCompletionRequestAssistantMessage](#schema-chat-completion-request-assistant-message) (`#/components/schemas/ChatCompletionRequestAssistantMessage`)

  - oneOf 4

    - 引用: [ChatCompletionRequestToolMessage](#schema-chat-completion-request-tool-message) (`#/components/schemas/ChatCompletionRequestToolMessage`)

  - oneOf 5

    - 引用: [ChatCompletionRequestLatestReminderMessage](#schema-chat-completion-request-latest-reminder-message) (`#/components/schemas/ChatCompletionRequestLatestReminderMessage`)

### schema-chat-completion-stream-options

**ChatCompletionStreamOptions** — `#/components/schemas/ChatCompletionStreamOptions`

流式输出相关选项。必须与 `stream: true` 一起使用；如果 `stream` 未设置为 `true`，API 会返回 `400` 错误。

- `type`: `object`

- `nullable`: `true`

- `default`: `null`

- **字段**

  - **`include_usage`** (可选)

    如果设置为 `true`，流式返回的所有块都会包含 `usage` 字段，其中除最后一个块外，该字段的值均为 `null`。如果不设置或设置为 `false`，则除最后一个块外，其余块都不含 `usage` 字段。

    无论是否设置，`data: [DONE]` 之前的最后一个块都会在其 `usage` 字段中给出整个请求的 token 使用统计信息。请注意，这里不会单独下发一个只含 usage 的块：统计信息附加在最后一个内容块上，该块的 `choices` 数组始终只包含一个元素，其中不含新增内容且 `finish_reason` 非 null。

    - `type`: `boolean`

**示例**

```json
null
```

### schema-chat-completion-tool

**ChatCompletionTool** — `#/components/schemas/ChatCompletionTool`

- title: `Function 工具`

- `type`: `object`

- `required`: `["type","function"]`

- **字段**

  - **`type`** (必填)

    tool 的类型，此场景下为 `function`。

    - `type`: `string`

    - `enum`: `["function"]`

  - **`function`** (必填)

    - 引用: [FunctionObject](#schema-function-object) (`#/components/schemas/FunctionObject`)

### schema-chat-completion-deep-seek-web-search-tool

**ChatCompletionDeepSeekWebSearchTool** — `#/components/schemas/ChatCompletionDeepSeekWebSearchTool`

- title: `DeepSeek 联网搜索工具`

DeepSeek 扩展。让模型联网搜索；开启思考时进行深度思考搜索。详见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#chat-completions-api)。

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    tool 的类型，此场景下为 `deepseek_web_search`。

    - `type`: `string`

    - `enum`: `["deepseek_web_search"]`

### schema-chat-completion-deep-seek-read-url-tool

**ChatCompletionDeepSeekReadUrlTool** — `#/components/schemas/ChatCompletionDeepSeekReadUrlTool`

- title: `DeepSeek 阅读链接工具`

DeepSeek 扩展。让模型阅读最后一条用户消息中的链接。详见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#read-links)。

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    tool 的类型，此场景下为 `deepseek_read_url`。

    - `type`: `string`

    - `enum`: `["deepseek_read_url"]`

### schema-chat-completion-tool-choice-option

**ChatCompletionToolChoiceOption** — `#/components/schemas/ChatCompletionToolChoiceOption`

控制模型调用 tool 的行为。

`none` 意味着模型不会调用任何 tool，而是生成一条消息。

`auto` 意味着模型可以选择生成一条消息或调用一个或多个 tool。

`required` 意味着模型必须调用一个或多个 tool。

通过 `{"type": "function", "function": {"name": "my_function"}}` 指定特定 tool，会强制模型调用该 tool。

当没有 tool 时，默认值为 `none`。如果有 tool 存在，默认值为 `auto`。

思考模式下不支持 `required` 和指定具体 tool 的用法，API 会返回 `400` 错误。请先关闭思考模式。声明了联网工具时，`required` 按 `auto` 处理。

- `type`: `["string","object"]`

- `nullable`: `true`

- **oneOf**

  - oneOf 1

    - 引用: [ChatCompletionToolChoice](#schema-chat-completion-tool-choice) (`#/components/schemas/ChatCompletionToolChoice`)

  - oneOf 2

    - 引用: [ChatCompletionNamedToolChoice](#schema-chat-completion-named-tool-choice) (`#/components/schemas/ChatCompletionNamedToolChoice`)

### schema-chat-completion-response-message

**ChatCompletionResponseMessage** — `#/components/schemas/ChatCompletionResponseMessage`

模型生成的 completion 消息。

- `type`: `object`

- `required`: `["role","content"]`

- **字段**

  - **`content`** (必填)

    该 completion 的内容。

    - `type`: `string`

    - `nullable`: `true`

  - **`reasoning_content`** (可选)

    仅适用于思考模式。内容为 assistant 消息中在最终答案之前的推理内容。

    - `type`: `string`

    - `nullable`: `true`

  - **`tool_calls`** (可选)

    - 引用: [ChatCompletionMessageToolCalls](#schema-chat-completion-message-tool-calls) (`#/components/schemas/ChatCompletionMessageToolCalls`)

  - **`role`** (必填)

    生成这条消息的角色。

    - `type`: `string`

    - `enum`: `["assistant"]`

  - **`annotations`** (可选)

    使用联网工具时返回。`content` 中的引用，见 [联网工具 - 引用](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#citations)。

    - `type`: `array`

    - **数组元素**

      - `type`: `object`

  - **`server_tool_calls`** (可选)

    DeepSeek 扩展字段，使用联网工具时返回。本次响应的服务端工具调用，每个元素是一步；下一轮请求中原样回传。见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#chat-completions-api)。

    - `type`: `array`

    - **数组元素**

      - `type`: `object`

  - **`title`** (可选)

    DeepSeek 扩展字段。会话标题，`title.enabled` 为 `true` 时返回。见 [会话标题指南](https://api-docs.deepseek.com/zh-cn/guides/conversation_title.md)。

    - `type`: `string`

  - **`refusal`** (可选)

    请求中的图片未通过模型内容安全审核时，指出被拦截的图片。见 [模型内容安全指南](https://api-docs.deepseek.com/zh-cn/guides/safety.md#handling-refusals)。

    - `type`: `string`

### schema-chat-completion-token-logprob

**ChatCompletionTokenLogprob** — `#/components/schemas/ChatCompletionTokenLogprob`

- `type`: `object`

- `required`: `["token","logprob","bytes","top_logprobs"]`

- **字段**

  - **`token`** (必填)

    输出的 token。

    - `type`: `string`

  - **`logprob`** (必填)

    该 token 的对数概率。`-9999.0` 代表该 token 的输出概率极小，不在 top 20 最可能输出的 token 中。

    - `type`: `number`

  - **`bytes`** (必填)

    一个包含该 token UTF-8 字节表示的整数列表。一般在一个 UTF-8 字符被拆分成多个 token 来表示时有用。如果 token 没有对应的字节表示，则该值为 `null`。

    - `type`: `array`

    - `nullable`: `true`

    - **数组元素**

      - `type`: `integer`

  - **`top_logprobs`** (必填)

    一个包含在该输出位置上，输出概率 top N 的 token 的列表，以及它们的对数概率。在罕见情况下，返回的 token 数量可能少于请求参数中指定的 `top_logprobs` 值。

    - `type`: `array`

    - **数组元素**

      - `type`: `object`

      - `required`: `["token","logprob","bytes"]`

      - **字段**

        - **`token`** (必填)

          输出的 token。

          - `type`: `string`

        - **`logprob`** (必填)

          该 token 的对数概率。`-9999.0` 代表该 token 的输出概率极小，不在 top 20 最可能输出的 token 中。

          - `type`: `number`

        - **`bytes`** (必填)

          一个包含该 token UTF-8 字节表示的整数列表。一般在一个 UTF-8 字符被拆分成多个 token 来表示时有用。如果 token 没有对应的字节表示，则该值为 `null`。

          - `type`: `array`

          - `nullable`: `true`

          - **数组元素**

            - `type`: `integer`

### schema-completion-usage

**CompletionUsage** — `#/components/schemas/CompletionUsage`

该对话补全请求的用量信息。

- `type`: `object`

- `required`: `["prompt_tokens","prompt_tokens_details","prompt_cache_hit_tokens","prompt_cache_miss_tokens","completion_tokens","total_tokens"]`

- **字段**

  - **`completion_tokens`** (必填)

    模型 completion 产生的 token 数。

    - `type`: `integer`

  - **`prompt_tokens`** (必填)

    用户 prompt 所包含的 token 数。该值等于 `prompt_cache_hit_tokens + prompt_cache_miss_tokens`

    - `type`: `integer`

  - **`prompt_tokens_details`** (必填)

    prompt tokens 的详细信息。

    - `type`: `object`

    - **字段**

      - **`cached_tokens`** (可选)

        用户 prompt 中，命中上下文缓存的 token 数。与 `prompt_cache_hit_tokens` 相同。

        - `type`: `integer`

  - **`prompt_cache_hit_tokens`** (必填)

    用户 prompt 中，命中上下文缓存的 token 数。

    - `type`: `integer`

  - **`prompt_cache_miss_tokens`** (必填)

    用户 prompt 中，未命中上下文缓存的 token 数。

    - `type`: `integer`

  - **`total_tokens`** (必填)

    该请求中，所有 token 的数量（prompt + completion）。

    - `type`: `integer`

  - **`completion_tokens_details`** (可选)

    completion tokens 的详细信息。

    - `type`: `object`

    - **字段**

      - **`reasoning_tokens`** (可选)

        推理模型所产生的思维链 token 数量

        - `type`: `integer`

      - **`safety_tokens`** (可选)

        DeepSeek 扩展字段。安全审核产生的 token 数，已包含在 `completion_tokens` 中。仅在 `safety_check` 为 `high` 时返回。

        - `type`: `integer`

        - `minimum`: `0`

  - **`server_tool_use`** (可选)

    使用联网工具时返回。搜索与抓取的次数；各项计数均为零时省略。详见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#chat-completions-api)。

    - `type`: `object`

    - **字段**

      - **`tool_search`** (可选)

        搜索次数，不含图片搜索。

        - `type`: `integer`

        - `minimum`: `0`

      - **`tool_fetch`** (可选)

        网页抓取次数。

        - `type`: `integer`

        - `minimum`: `0`

      - **`tool_image_search`** (可选)

        图片搜索次数。

        - `type`: `integer`

        - `minimum`: `0`

### schema-chat-completion-stream-response-delta

**ChatCompletionStreamResponseDelta** — `#/components/schemas/ChatCompletionStreamResponseDelta`

流式返回的一个 completion 增量。

- `type`: `object`

- **字段**

  - **`content`** (可选)

    completion 增量的内容。

    - `type`: `string`

    - `nullable`: `true`

  - **`reasoning_content`** (可选)

    仅适用于思考模式。内容为 assistant 消息中在最终答案之前的推理内容。

    - `type`: `string`

    - `nullable`: `true`

  - **`role`** (可选)

    产生这条消息的角色。

    - `type`: `string`

    - `enum`: `["assistant"]`

  - **`tool_calls`** (可选)

    模型生成的 tool 调用，例如 function 调用。每个 tool 调用的第一个 chunk 携带 `id`、`type` 和 `function` 字段，后续 chunk 只携带 function 参数。

    - `type`: `array`

    - **数组元素**

      - 引用: [ChatCompletionMessageToolCallChunk](#schema-chat-completion-message-tool-call-chunk) (`#/components/schemas/ChatCompletionMessageToolCallChunk`)

  - **`annotations`** (可选)

    使用联网工具时返回。`content` 中的引用，见 [联网工具 - 引用](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#citations)。流式输出时只在最后一个 chunk 中出现一次。

    - `type`: `array`

    - **数组元素**

      - `type`: `object`

  - **`server_tool_calls`** (可选)

    DeepSeek 扩展字段，使用联网工具时返回。本次响应的服务端工具调用，每个元素是一步；下一轮请求中原样回传。见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#chat-completions-api)。流式输出时只在最后一个 chunk 中出现一次。

    - `type`: `array`

    - **数组元素**

      - `type`: `object`

  - **`title`** (可选)

    DeepSeek 扩展字段。会话标题，`title.enabled` 为 `true` 时返回。见 [会话标题指南](https://api-docs.deepseek.com/zh-cn/guides/conversation_title.md)。流式输出时只在最后一个 chunk 中出现一次。

    - `type`: `string`

  - **`refusal`** (可选)

    请求中的图片未通过模型内容安全审核时，指出被拦截的图片。见 [模型内容安全指南](https://api-docs.deepseek.com/zh-cn/guides/safety.md#handling-refusals)。流式输出时只在最后一个 chunk 中出现一次。

    - `type`: `string`

### schema-chat-completion-request-system-message

**ChatCompletionRequestSystemMessage** — `#/components/schemas/ChatCompletionRequestSystemMessage`

- title: `System message`

- `type`: `object`

- `required`: `["content","role"]`

- **字段**

  - **`content`** (必填)

    system 消息的内容。

    - `type`: `string`

  - **`role`** (必填)

    该消息的发起角色，其值为 `system`。

    - `type`: `string`

    - `enum`: `["system"]`

  - **`name`** (可选)

    可以选填的参与者的名称，为模型提供信息以区分相同角色的参与者。

    - `type`: `string`

### schema-chat-completion-request-user-message

**ChatCompletionRequestUserMessage** — `#/components/schemas/ChatCompletionRequestUserMessage`

- title: `User message`

- `type`: `object`

- `required`: `["content","role"]`

- **字段**

  - **`content`** (必填)

    user 消息的内容。可以是字符串，也可以是内容块数组（可携带图片）。详见[图像理解指南](https://api-docs.deepseek.com/zh-cn/guides/vision.md)。

    - **oneOf**

      - oneOf 1

        - title: `Text content`

        - `type`: `string`

      - oneOf 2

        - title: `Array of content parts`

        - `type`: `array`

        - `minItems`: `1`

        - **数组元素**

          - 引用: [ChatCompletionRequestContentPart](#schema-chat-completion-request-content-part) (`#/components/schemas/ChatCompletionRequestContentPart`)

  - **`role`** (必填)

    该消息的发起角色，其值为 `user`。

    - `type`: `string`

    - `enum`: `["user"]`

  - **`name`** (可选)

    可以选填的参与者的名称，为模型提供信息以区分相同角色的参与者。

    - `type`: `string`

### schema-chat-completion-request-assistant-message

**ChatCompletionRequestAssistantMessage** — `#/components/schemas/ChatCompletionRequestAssistantMessage`

- title: `Assistant message`

- `type`: `object`

- `required`: `["role","content"]`

- **字段**

  - **`content`** (必填)

    assistant 消息的内容。

    - `nullable`: `true`

    - `type`: `string`

  - **`role`** (必填)

    该消息的发起角色，其值为 `assistant`。

    - `type`: `string`

    - `enum`: `["assistant"]`

  - **`name`** (可选)

    可以选填的参与者的名称，为模型提供信息以区分相同角色的参与者。

    - `type`: `string`

  - **`prefix`** (可选)

    (Beta) 设置此参数为 `true`，来强制模型在其回答中以此 `assistant` 消息中提供的前缀内容开始。

    您必须设置 `base_url="https://api.deepseek.com/beta"` 来使用此功能。

    - `type`: `bool`

  - **`reasoning_content`** (可选)

    (Beta) 用于思考模式下在[对话前缀续写](https://api-docs.deepseek.com/zh-cn/guides/chat_prefix_completion.md)功能下，作为最后一条 assistant 思维链内容的输入。使用此功能时，`prefix` 参数必须设置为 `true`。

    - `nullable`: `true`

    - `type`: `string`

  - **`server_tool_calls`** (可选)

    DeepSeek 扩展字段。此前响应中的 `server_tool_calls`，原样回传。见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#chat-completions-api)。

    - `type`: `array`

    - **数组元素**

      - `type`: `object`

### schema-chat-completion-request-tool-message

**ChatCompletionRequestToolMessage** — `#/components/schemas/ChatCompletionRequestToolMessage`

- title: `Tool message`

- `type`: `object`

- `required`: `["role","content","tool_call_id"]`

- **字段**

  - **`role`** (必填)

    该消息的发起角色，其值为 `tool`。

    - `type`: `string`

    - `enum`: `["tool"]`

  - **`content`** (必填)

    - title: `Text content`

    tool 消息的内容。可以是字符串，也可以是内容块数组（可以携带图片）。详见 [Vision 指南](https://api-docs.deepseek.com/zh-cn/guides/vision.md)。

    - **oneOf**

      - oneOf 1

        - title: `Text content`

        - `type`: `string`

      - oneOf 2

        - title: `Array of content parts`

        - `type`: `array`

        - `minItems`: `1`

        - **数组元素**

          - 引用: [ChatCompletionRequestContentPart](#schema-chat-completion-request-content-part) (`#/components/schemas/ChatCompletionRequestContentPart`)

  - **`tool_call_id`** (必填)

    此消息所响应的 tool call 的 ID。

    - `type`: `string`

### schema-chat-completion-request-latest-reminder-message

**ChatCompletionRequestLatestReminderMessage** — `#/components/schemas/ChatCompletionRequestLatestReminderMessage`

- title: `Latest reminder message`

DeepSeek 扩展。与 DeepSeek 网页端一样，向模型提供当前日期、地点、平台与语言。请紧挨着放在它所属的 `user` 消息之前，放在其他位置返回 `400`。详见 [用户元信息标记指南](https://api-docs.deepseek.com/zh-cn/guides/latest_reminder.md)。

- `type`: `object`

- `required`: `["role","content"]`

- **字段**

  - **`role`** (必填)

    该消息的发起角色，其值为 `latest_reminder`。

    - `type`: `string`

    - `enum`: `["latest_reminder"]`

  - **`content`** (必填)

    `<date>,<weekday>,<location>,<platform>,<language>`，例如 `2026-11-11,星期三,新加坡,Web,中文`。

    - `type`: `string`

### schema-function-object

**FunctionObject** — `#/components/schemas/FunctionObject`

- `type`: `object`

- `required`: `["name"]`

- **字段**

  - **`description`** (可选)

    function 的功能描述，供模型理解何时以及如何调用该 function。

    - `type`: `string`

  - **`name`** (必填)

    要调用的 function 名称。必须由 a-z、A-Z、0-9 字符组成，或包含下划线和连字符，最大长度为 128 个字符。

    - `type`: `string`

  - **`parameters`** (可选)

    - 引用: [FunctionParameters](#schema-function-parameters) (`#/components/schemas/FunctionParameters`)

  - **`strict`** (可选)

    如果设置为 `true`，API 将在函数调用中使用 strict 模式，以确保输出始终符合函数的 JSON schema 定义。该功能为 Beta 功能，详细使用方式请参阅[Tool Calls 指南](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md)

    - `type`: `boolean`

    - `default`: `false`

### schema-chat-completion-tool-choice

**ChatCompletionToolChoice** — `#/components/schemas/ChatCompletionToolChoice`

- `type`: `string`

- `enum`: `["none","auto","required"]`

### schema-chat-completion-named-tool-choice

**ChatCompletionNamedToolChoice** — `#/components/schemas/ChatCompletionNamedToolChoice`

指定模型应使用的 tool。用于强制模型调用特定 function。

- `type`: `object`

- `required`: `["type","function"]`

- **字段**

  - **`type`** (必填)

    tool 的类型。目前，仅支持 `function`。

    - `type`: `string`

    - `enum`: `["function"]`

  - **`function`** (必填)

    - `type`: `object`

    - `required`: `["name"]`

    - **字段**

      - **`name`** (必填)

        要调用的函数名称。

        - `type`: `string`

### schema-chat-completion-message-tool-calls

**ChatCompletionMessageToolCalls** — `#/components/schemas/ChatCompletionMessageToolCalls`

模型生成的 tool 调用，例如 function 调用。

- `type`: `array`

- **数组元素**

  - 引用: [ChatCompletionMessageToolCall](#schema-chat-completion-message-tool-call) (`#/components/schemas/ChatCompletionMessageToolCall`)

### schema-chat-completion-message-tool-call-chunk

**ChatCompletionMessageToolCallChunk** — `#/components/schemas/ChatCompletionMessageToolCallChunk`

- `type`: `object`

- `required`: `["index"]`

- **字段**

  - **`index`** (必填)

    - `type`: `integer`

  - **`id`** (可选)

    tool 的 ID。

    - `type`: `string`

  - **`type`** (可选)

    tool 的类型。目前仅支持 `function`。

    - `type`: `string`

    - `enum`: `["function"]`

  - **`function`** (可选)

    - `type`: `object`

    - **字段**

      - **`name`** (可选)

        要调用的 function 名。

        - `type`: `string`

      - **`arguments`** (可选)

        要调用的 function 的参数，由模型生成，格式为 JSON。请注意，模型并不总是生成有效的 JSON，并且可能会臆造出你的函数模式中未定义的参数。在调用函数之前，请在代码中验证这些参数。

        - `type`: `string`

### schema-chat-completion-request-content-part

**ChatCompletionRequestContentPart** — `#/components/schemas/ChatCompletionRequestContentPart`

- **oneOf**

  - oneOf 1

    - 引用: [ChatCompletionRequestContentPartText](#schema-chat-completion-request-content-part-text) (`#/components/schemas/ChatCompletionRequestContentPartText`)

  - oneOf 2

    - 引用: [ChatCompletionRequestContentPartImage](#schema-chat-completion-request-content-part-image) (`#/components/schemas/ChatCompletionRequestContentPartImage`)

  - oneOf 3

    - 引用: [ChatCompletionRequestContentPartFile](#schema-chat-completion-request-content-part-file) (`#/components/schemas/ChatCompletionRequestContentPartFile`)

### schema-function-parameters

**FunctionParameters** — `#/components/schemas/FunctionParameters`

function 的输入参数，以 JSON Schema 对象描述。请参阅[Tool Calls 指南](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md)获取示例，并参阅[JSON Schema 参考](https://json-schema.org/understanding-json-schema/)了解有关格式的文档。省略 `parameters` 会定义一个参数列表为空的 function。

- `type`: `object`

- **additionalProperties**

  - 数据结构: `true`

### schema-chat-completion-message-tool-call

**ChatCompletionMessageToolCall** — `#/components/schemas/ChatCompletionMessageToolCall`

- `type`: `object`

- `required`: `["id","type","function"]`

- **字段**

  - **`id`** (必填)

    tool 调用的 ID。

    - `type`: `string`

  - **`type`** (必填)

    tool 的类型。目前仅支持 `function`。

    - `type`: `string`

    - `enum`: `["function"]`

  - **`function`** (必填)

    模型调用的 function。

    - `type`: `object`

    - `required`: `["name","arguments"]`

    - **字段**

      - **`name`** (必填)

        模型调用的 function 名。

        - `type`: `string`

      - **`arguments`** (必填)

        要调用的 function 的参数，由模型生成，格式为 JSON。请注意，模型并不总是生成有效的 JSON，并且可能会臆造出你函数模式中未定义的参数。在调用函数之前，请在代码中验证这些参数。

        - `type`: `string`

### schema-chat-completion-request-content-part-text

**ChatCompletionRequestContentPartText** — `#/components/schemas/ChatCompletionRequestContentPartText`

- title: `Text content part`

- `type`: `object`

- `required`: `["type","text"]`

- **字段**

  - **`type`** (必填)

    内容块的类型，此场景下为 `text`。

    - `type`: `string`

    - `enum`: `["text"]`

  - **`text`** (必填)

    文本内容。

    - `type`: `string`

### schema-chat-completion-request-content-part-image

**ChatCompletionRequestContentPartImage** — `#/components/schemas/ChatCompletionRequestContentPartImage`

- title: `Image content part`

- `type`: `object`

- `required`: `["type","image_url"]`

- **字段**

  - **`type`** (必填)

    内容块的类型，此场景下为 `image_url`。

    - `type`: `string`

    - `enum`: `["image_url"]`

  - **`image_url`** (必填)

    - `type`: `object`

    - `required`: `["url"]`

    - **字段**

      - **`url`** (必填)

        图片的 `http(s)` URL（最多 8192 个字符）或 base64 编码的 data URL（`data:image/jpeg;base64,...`）。支持的格式：JPEG、PNG、GIF、WebP。

        - `type`: `string`

      - **`detail`** (可选)

        控制图片的处理方式。`low` 将图片缩小到 512x512（更快、更省 token）；`high`、`original` 与 `auto` 保留原图。

        - `type`: `string`

        - `enum`: `["low","high","original","auto"]`

### schema-chat-completion-request-content-part-file

**ChatCompletionRequestContentPartFile** — `#/components/schemas/ChatCompletionRequestContentPartFile`

- title: `File content part`

`file_id` 与 `file_data` 必须二选一：两者都不传返回 `400` 错误（"file must have a file\_id or file\_data"）；两者都传返回 `400` 错误（"file cannot have both file\_id and file\_data"）。

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    内容块的类型，此场景下为 `file`。

    - `type`: `string`

    - `enum`: `["file"]`

  - **`file_id`** (可选)

    通过 [Files API](https://api-docs.deepseek.com/zh-cn/guides/files_api.md) 上传的文件 ID，形如 `file-api-...`。与 `file_data` 互斥。

    - `type`: `string`

  - **`file_data`** (可选)

    图片的 base64 编码 data URL（`data:image/jpeg;base64,...`）。与 `file_id` 互斥。

    - `type`: `string`

  - **`filename`** (可选)

    可选的文件名，仅在配合 `file_data` 时有效。

    - `type`: `string`
# Responses API

以 OpenAI Responses API 格式创建模型响应。

该 API 是**无状态**的：服务端不存储响应与会话。多轮对话需要客户端在每次请求的 `input` 中回传完整对话历史。详细说明（含完整的参数兼容性表）请参考 [Responses API 指南](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md)。

## 接口

```http
POST /responses
```

operationId: `createResponse`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 请求体

**必填**

### application/json

- 引用: [CreateResponseRequest](#schema-create-response-request) (`#/components/schemas/CreateResponseRequest`)

## 响应

### 200 (No streaming)

OK, 返回一个 `response` 对象。

#### application/json

- 引用: [Response](#schema-response) (`#/components/schemas/Response`)

**示例**

```json
{
  "id": "387b53c1-7ad2-4259-9298-61b139f5bd20",
  "object": "response",
  "created_at": 1793084842,
  "status": "completed",
  "background": false,
  "completed_at": 1793084843,
  "content_filters": null,
  "error": null,
  "frequency_penalty": 0.0,
  "incomplete_details": null,
  "instructions": null,
  "max_output_tokens": 32,
  "max_tool_calls": null,
  "model": "deepseek-flash",
  "moderation": null,
  "output": [
    {
      "type": "message",
      "id": "4e706f35-6ea2-468a-bd19-a9c1adc54726",
      "status": "completed",
      "content": [
        {
          "type": "output_text",
          "annotations": [],
          "logprobs": [],
          "text": "Hello! 👋 How can I help you today?"
        }
      ],
      "phase": "final_answer",
      "role": "assistant"
    }
  ],
  "parallel_tool_calls": true,
  "presence_penalty": 0.0,
  "previous_response_id": null,
  "prompt_cache_key": null,
  "prompt_cache_retention": null,
  "reasoning": {
    "effort": "none",
    "summary": null
  },
  "safety_identifier": null,
  "service_tier": "default",
  "store": false,
  "temperature": 1.0,
  "text": {
    "format": {
      "type": "text"
    },
    "verbosity": null
  },
  "tool_choice": "auto",
  "tools": [],
  "top_logprobs": 0,
  "top_p": 1.0,
  "truncation": "disabled",
  "usage": {
    "input_tokens": 7,
    "input_tokens_details": {
      "cached_tokens": 0
    },
    "output_tokens": 11,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 18
  },
  "user": null,
  "metadata": {}
}
```

### 200 (Streaming)

OK, 返回语义化的流式 SSE 事件序列。每个事件带有表示事件类型的 `event` 字段和递增的 `sequence_number`。最后一个事件是 `response.completed` / `response.incomplete` / `response.failed`（没有 `data: [DONE]` 消息）。完整事件列表请参考 [Responses API 指南](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md#streaming)。

#### text/event-stream

- `type`: `array`

- **数组元素**

  - `type`: `object`

**示例**

```
event: response.created
data: {"type":"response.created","response":{"id":"19460ef2-58da-46c5-9510-9e7b04c47e4a","object":"response","created_at":1793084908,"status":"in_progress","background":false,"completed_at":null,"content_filters":null,"error":null,"frequency_penalty":0.0,"incomplete_details":null,"instructions":null,"max_output_tokens":32,"max_tool_calls":null,"model":"deepseek-flash","moderation":null,"output":[],"parallel_tool_calls":true,"presence_penalty":0.0,"previous_response_id":null,"prompt_cache_key":null,"prompt_cache_retention":null,"reasoning":{"effort":"none","summary":null},"safety_identifier":null,"service_tier":"default","store":false,"temperature":1.0,"text":{"format":{"type":"text"},"verbosity":null},"tool_choice":"auto","tools":[],"top_logprobs":0,"top_p":1.0,"truncation":"disabled","usage":null,"user":null,"metadata":{}},"sequence_number":0}

event: response.in_progress
data: {"type":"response.in_progress","response":{"id":"19460ef2-58da-46c5-9510-9e7b04c47e4a","object":"response","created_at":1793084908,"status":"in_progress","background":false,"completed_at":null,"content_filters":null,"error":null,"frequency_penalty":0.0,"incomplete_details":null,"instructions":null,"max_output_tokens":32,"max_tool_calls":null,"model":"deepseek-flash","moderation":null,"output":[],"parallel_tool_calls":true,"presence_penalty":0.0,"previous_response_id":null,"prompt_cache_key":null,"prompt_cache_retention":null,"reasoning":{"effort":"none","summary":null},"safety_identifier":null,"service_tier":"default","store":false,"temperature":1.0,"text":{"format":{"type":"text"},"verbosity":null},"tool_choice":"auto","tools":[],"top_logprobs":0,"top_p":1.0,"truncation":"disabled","usage":null,"user":null,"metadata":{}},"sequence_number":1}

event: response.output_item.added
data: {"type":"response.output_item.added","item":{"type":"message","id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","status":"in_progress","content":[],"phase":"final_answer","role":"assistant"},"output_index":0,"sequence_number":2}

event: response.content_part.added
data: {"type":"response.content_part.added","content_index":0,"item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","output_index":0,"part":{"type":"output_text","annotations":[],"logprobs":[],"text":""},"sequence_number":3}

event: response.output_text.delta
data: {"type":"response.output_text.delta","content_index":0,"delta":"Hello","item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":4}

event: response.output_text.delta
data: {"type":"response.output_text.delta","content_index":0,"delta":"!","item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":5}

event: response.output_text.delta
data: {"type":"response.output_text.delta","content_index":0,"delta":" 👋","item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":6}

event: response.output_text.delta
data: {"type":"response.output_text.delta","content_index":0,"delta":" How","item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":7}

event: response.output_text.delta
data: {"type":"response.output_text.delta","content_index":0,"delta":" can","item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":8}

event: response.output_text.delta
data: {"type":"response.output_text.delta","content_index":0,"delta":" I","item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":9}

event: response.output_text.delta
data: {"type":"response.output_text.delta","content_index":0,"delta":" help","item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":10}

event: response.output_text.delta
data: {"type":"response.output_text.delta","content_index":0,"delta":" you","item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":11}

event: response.output_text.delta
data: {"type":"response.output_text.delta","content_index":0,"delta":" today","item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":12}

event: response.output_text.delta
data: {"type":"response.output_text.delta","content_index":0,"delta":"?","item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":13}

event: response.output_text.done
data: {"type":"response.output_text.done","content_index":0,"item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","logprobs":[],"output_index":0,"sequence_number":14,"text":"Hello! 👋 How can I help you today?"}

event: response.content_part.done
data: {"type":"response.content_part.done","content_index":0,"item_id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","output_index":0,"part":{"type":"output_text","annotations":[],"logprobs":[],"text":"Hello! 👋 How can I help you today?"},"sequence_number":15}

event: response.output_item.done
data: {"type":"response.output_item.done","item":{"type":"message","id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","status":"completed","content":[{"type":"output_text","annotations":[],"logprobs":[],"text":"Hello! 👋 How can I help you today?"}],"phase":"final_answer","role":"assistant"},"output_index":0,"sequence_number":16}

event: response.completed
data: {"type":"response.completed","response":{"id":"19460ef2-58da-46c5-9510-9e7b04c47e4a","object":"response","created_at":1793084908,"status":"completed","background":false,"completed_at":1793084909,"content_filters":null,"error":null,"frequency_penalty":0.0,"incomplete_details":null,"instructions":null,"max_output_tokens":32,"max_tool_calls":null,"model":"deepseek-flash","moderation":null,"output":[{"type":"message","id":"7b653eb5-6012-4257-ba1a-4e9dce20bd25","status":"completed","content":[{"type":"output_text","annotations":[],"logprobs":[],"text":"Hello! 👋 How can I help you today?"}],"phase":"final_answer","role":"assistant"}],"parallel_tool_calls":true,"presence_penalty":0.0,"previous_response_id":null,"prompt_cache_key":null,"prompt_cache_retention":null,"reasoning":{"effort":"none","summary":null},"safety_identifier":null,"service_tier":"default","store":false,"temperature":1.0,"text":{"format":{"type":"text"},"verbosity":null},"tool_choice":"auto","tools":[],"top_logprobs":0,"top_p":1.0,"truncation":"disabled","usage":{"input_tokens":7,"input_tokens_details":{"cached_tokens":0},"output_tokens":11,"output_tokens_details":{"reasoning_tokens":0},"total_tokens":18},"user":null,"metadata":{}},"sequence_number":17}
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
curl --silent --show-error --max-time 60 "https://api.deepseek.com/responses" \
  --header "Authorization: Bearer ${DEEPSEEK_API_KEY}" \
  --header "Content-Type: application/json" \
  --data '{
  "model": "deepseek-flash",
  "input": "Say hello.",
  "max_output_tokens": 32,
  "reasoning": {
    "effort": "none"
  },
  "stream": false
}'
```

### Python — OpenAI SDK

```python
# Set DEEPSEEK_API_KEY to your API key before running this example.
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
    timeout=60.0,
)

response = client.responses.create(
    model="deepseek-flash",
    input="Say hello.",
    max_output_tokens=32,
    reasoning={"effort": "none"},
    stream=False,
)
print(response.model_dump_json(indent=2))
```

## 引用的数据结构

### schema-create-response-request

**CreateResponseRequest** — `#/components/schemas/CreateResponseRequest`

- `type`: `object`

- `required`: `["model"]`

- **字段**

  - **`model`** (必填)

    使用的模型的 ID。请使用 `deepseek-flash` 或 `deepseek-v4-pro`。

    - `type`: `string`

    - `enum`: `["deepseek-flash","deepseek-v4-pro"]`

    **示例**

    ```json
    "deepseek-flash"
    ```

  - **`input`** (可选)

    模型的输入。既可以传纯字符串（视作一条 `user` 消息），也可以传输入 item 列表。

    支持的输入 item 类型为 `message` / `function_call` / `function_call_output` / `custom_tool_call` / `custom_tool_call_output` / `reasoning` / `web_search_call` / `tool_search_call` / `tool_search_output`，其他类型会被忽略。`tool_search_call` 与 `tool_search_output` 在 `deepseek-flash` 下支持，用于加载客户端执行的 `tool_search` 调用搜索到的工具。消息角色支持 `user` / `assistant` / `system` / `developer`（`developer` 在 `deepseek-flash` 上视同 `system`，在 `deepseek-v4-pro` 上视同 `user`）。使用 `deepseek-flash` 模型时，`user` / `system` / `developer` 消息 item 以及 `function_call_output` / `custom_tool_call_output` item 的 `output` 中支持 `input_image` 内容块；`assistant` 消息中的图片将返回 `400` 错误。`user` 消息中支持用 `input_file` 的 `file_id` 引用已上传的文件，见[文件解析](https://api-docs.deepseek.com/zh-cn/guides/document_parsing.md)；`file_url` 不支持。

    `input` 与 `instructions` 至少传一个。

    使用联网工具或 `safety_check` 为 `high` 时，部分输入 item 不被接受。详见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#responses-api)。

    - `nullable`: `true`

    - **oneOf**

      - oneOf 1

        - title: `Text input`

        - `type`: `string`

      - oneOf 2

        - title: `Input item list`

        - `type`: `array`

        - **数组元素**

          - 引用: [ResponseInputItem](#schema-response-input-item) (`#/components/schemas/ResponseInputItem`)

  - **`instructions`** (可选)

    系统级指令，作为模型上下文中的第一条 system 消息。

    - `type`: `string`

    - `nullable`: `true`

  - **`reasoning`** (可选)

    思考模式配置。

    - `type`: `object`

    - `nullable`: `true`

    - **字段**

      - **`effort`** (可选)

        控制思考模式开关与思考强度。`none` 关闭思考模式；`low` / `high` / `max` 开启思考模式。不传时使用模型默认的思考行为（默认开启）。出于兼容考虑，`minimal` 映射为 `low`，`medium` / `xhigh` 映射为 `high`。

        - `type`: `string`

        - `enum`: `["none","low","high","max"]`

  - **`max_output_tokens`** (可选)

    响应可生成的 token 数上限，包含可见的输出 token 与思维链 token。

    - `type`: `integer`

    - `nullable`: `true`

    **示例**

    ```json
    4096
    ```

  - **`stream`** (可选)

    如果设置为 `true`，响应将以语义化的流式 SSE 事件返回。最后一个事件是 `response.completed` / `response.incomplete` / `response.failed`（没有 `data: [DONE]` 消息）。完整事件列表请参考 [Responses API 指南](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md#streaming)。

    - `type`: `boolean`

    - `nullable`: `true`

    - `default`: `false`

  - **`temperature`** (可选)

    采样温度，介于 0 和 2 之间。更高的值（如 0.8）会使输出更随机，而更低的值（如 0.2）会使其更加集中和确定。思考模式下不生效。

    - `type`: `number`

    - `minimum`: `0`

    - `maximum`: `2`

    - `default`: `1`

    - `nullable`: `true`

    **示例**

    ```json
    1
    ```

  - **`top_p`** (可选)

    用于调节输出的随机性，可替代 `temperature`。实际生效值取决于模型和模式：

    - `deepseek-flash`：思考模式下默认值为 1.0，低于 0.95 的取值会按 0.95 处理；非思考模式下恒为 1.0，传入的值会被忽略。

    - `deepseek-v4-pro`：思考模式下，启用工具调用时恒为 0.95，否则恒为 1.0，传入的值会被忽略。即使提供了 `tools`，将 `tool_choice` 设为 `none` 也会关闭工具调用。非思考模式下使用传入的值，默认值为 1.0。

    - `type`: `number`

    - `minimum`: `0`

    - `maximum`: `1`

    - `nullable`: `true`

    **示例**

    ```json
    1
    ```

  - **`text`** (可选)

    文本输出配置。

    - `type`: `object`

    - `nullable`: `true`

    - **字段**

      - **`format`** (可选)

        输出格式。`{"type": "text"}`（默认）为纯文本输出；`{"type": "json_object"}` 为 JSON 模式；`{"type": "json_schema", "name": ..., "schema": ...}` 为结构化输出，输出符合给定的 JSON Schema。

        省略 `text`、将 `text` 设为 `null`，或省略 `format` 时，使用纯文本输出。提供 `format` 对象时，`type` 必填。

        - `type`: `object`

        - `required`: `["type"]`

        - **字段**

          - **`type`** (必填)

            - `type`: `string`

            - `enum`: `["text","json_object","json_schema"]`

          - **`name`** (可选)

            schema 的名称。`type` 为 `json_schema` 时必填。

            - `type`: `string`

          - **`schema`** (可选)

            输出必须符合的 JSON Schema。`type` 为 `json_schema` 时必填。

            - `type`: `object`

  - **`tools`** (可选)

    模型可能会调用的工具的列表。函数名必须非空、不超过 128 个字符、匹配 `^[a-zA-Z0-9_-]+$`，且所有工具的名称必须唯一。支持 `function` 工具；`web_search` 在 `deepseek-v4-pro` 下支持；客户端执行的 `tool_search` 工具在 `deepseek-flash` 下支持，用于在对话中途加载工具定义；其余内置工具类型会被忽略。详情请参考 [Responses API 指南](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md) 与[延迟加载工具](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md#deferred-tool-loading)。

    - `type`: `array`

    - `nullable`: `true`

    - **数组元素**

      - 引用: [ResponseTool](#schema-response-tool) (`#/components/schemas/ResponseTool`)

    **示例**

    ```json
    null
    ```

  - **`tool_choice`** (可选)

    控制模型调用工具的行为。

    `none` 意味着模型不会调用任何工具，而是生成一条消息。

    `auto`（默认）意味着模型可以选择生成一条消息或调用一个或多个工具。

    `required` 意味着模型必须调用一个或多个工具。

    通过 `{"type": "function", "name": "my_function"}` 指定特定工具，会强制模型调用该工具。

    - `nullable`: `true`

    - **oneOf**

      - oneOf 1

        - title: `Tool choice mode`

        - `type`: `string`

        - `enum`: `["none","auto","required"]`

      - oneOf 2

        - title: `Named tool choice`

        Forces the model to call the specified tool. `name` is required when `type` is `function`.

        - `type`: `object`

        - `required`: `["type"]`

        - **字段**

          - **`type`** (必填)

            - `type`: `string`

            - `enum`: `["function"]`

          - **`name`** (可选)

            The name of the function to call. Required when `type` is `function`.

            - `type`: `string`

  - **`top_logprobs`** (可选)

    一个介于 0 到 20 之间的整数 N，指定每个输出位置返回输出概率 top N 的 token，且返回这些 token 的对数概率。

    - `type`: `integer`

    - `minimum`: `0`

    - `maximum`: `20`

    - `nullable`: `true`

    - `default`: `null`

    **示例**

    ```json
    null
    ```

  - **`user`** (可选)

    自定义终端用户标识。建议仅使用英文字母、数字、下划线（`_`）和连字符（`-`）。UTF-8 编码后不得超过 512 字节。请勿在其中包含用户隐私信息。

    - 可用于区分您业务侧的用户身份，以帮助我们进行内容安全审核；也可用于 KVCache 隔离与调度隔离。详情请参考[限速与用户隔离](https://api-docs.deepseek.com/zh-cn/quick_start/rate_limit.md)

    * `type`: `string`

    * `nullable`: `true`

  - **`safety_check`** (可选)

    DeepSeek 扩展字段。`level` 设为 `high` 时开启基础风控，审核模型的输入与输出。详见 [模型内容安全指南](https://api-docs.deepseek.com/zh-cn/guides/safety.md)。

    - `type`: `object`

    - `nullable`: `true`

    - `required`: `["level"]`

    - **字段**

      - **`level`** (必填)

        `high`：开启基础风控。`low`：默认检查，与不传 `safety_check` 相同。

        - `type`: `string`

        - `enum`: `["low","high"]`

  - **`title`** (可选)

    DeepSeek 扩展字段。传入 `{"enabled": true}`，响应会带上简短的会话标题。详见 [会话标题指南](https://api-docs.deepseek.com/zh-cn/guides/conversation_title.md)。

    - `type`: `object`

    - `nullable`: `true`

    - `required`: `["enabled"]`

    - **字段**

      - **`enabled`** (必填)

        是否返回会话标题。

        - `type`: `boolean`

    - **additionalProperties**

      - 数据结构: `false`

### schema-response

**Response** — `#/components/schemas/Response`

OpenAI Responses API 格式的模型响应对象。

- `type`: `object`

- `required`: `["id","object","created_at","status","model","output"]`

- **字段**

  - **`id`** (必填)

    该响应的唯一标识符。

    - `type`: `string`

  - **`object`** (必填)

    object 的类型，其值恒为 `response`。

    - `type`: `string`

    - `enum`: `["response"]`

  - **`created_at`** (必填)

    标志响应创建时间的 Unix 时间戳（以秒为单位）。

    - `type`: `integer`

  - **`status`** (必填)

    响应的状态。

    - `type`: `string`

    - `enum`: `["in_progress","completed","incomplete","failed"]`

  - **`error`** (可选)

    响应失败时的错误对象，包含 `code` 和 `message` 字段。

    - `type`: `object`

    - `nullable`: `true`

  - **`incomplete_details`** (可选)

    响应不完整的原因详情。`reason` 字段可能为 `max_output_tokens` 或 `content_filter`。

    - `type`: `object`

    - `nullable`: `true`

    - **字段**

      - **`reason`** (可选)

        - `type`: `string`

        - `enum`: `["max_output_tokens","content_filter"]`

  - **`model`** (必填)

    生成该响应的模型。

    - `type`: `string`

  - **`output`** (必填)

    模型生成的输出 item 列表。思考模式下，思维链以 `reasoning` item 的形式在 `message` item 之前返回。函数调用以 `function_call` item 返回。

    - `type`: `array`

    - **数组元素**

      - 引用: [ResponseOutputItem](#schema-response-output-item) (`#/components/schemas/ResponseOutputItem`)

  - **`title`** (可选)

    DeepSeek 扩展字段。会话标题，只在请求开启了 `title` 且生成了标题时出现。流式响应请从结束事件的 `response.title` 中读取。

    - `type`: `string`

  - **`usage`** (可选)

    - 引用: [ResponseUsage](#schema-response-usage) (`#/components/schemas/ResponseUsage`)

### schema-response-input-item

**ResponseInputItem** — `#/components/schemas/ResponseInputItem`

输入 item。支持的类型为 `message` / `function_call` / `function_call_output` / `custom_tool_call` / `custom_tool_call_output` / `reasoning` / `web_search_call` / `tool_search_call` / `tool_search_output`，其他类型会被忽略。`reasoning` 和 `function_call` item 会由服务端自动归并到相邻的 assistant 消息中。上一次响应返回的 `web_search_call` item 可以回传，以将其搜索结果还原到上下文中。上一次响应返回的 `tool_search_call` item 会和匹配的 `tool_search_output` item 一起回传，以加载搜索到的工具；该能力在 `deepseek-flash` 下支持。多轮对话中的回传规则请参考 [Responses API 指南](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md#multi-turn-conversation) 与[延迟加载工具](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md#deferred-tool-loading)。

- `type`: `object`

- **字段**

  - **`type`** (可选)

    输入 item 的类型。对于 `message` item，如果传了 `role`，此字段可省略。`custom_tool_call` / `custom_tool_call_output` item 配合 `apply_patch` custom 工具使用。`web_search_call` item 用于还原上一次服务端搜索的结果。`tool_search_call` / `tool_search_output` item 用于加载客户端执行的 `tool_search` 调用搜索到的工具。

    - `type`: `string`

    - `enum`: `["message","function_call","function_call_output","custom_tool_call","custom_tool_call_output","reasoning","web_search_call","tool_search_call","tool_search_output"]`

  - **`role`** (可选)

    用于 `message` item。消息作者的角色。`developer` 在 `deepseek-flash` 上视同 `system`，在 `deepseek-v4-pro` 上视同 `user`。

    - `type`: `string`

    - `enum`: `["user","assistant","system","developer"]`

  - **`content`** (可选)

    用于 `message` item 时为消息内容，可以是纯字符串或 `input_text` / `output_text` / `input_image` 内容块列表。用于 `reasoning` item 时为 `reasoning_text` 内容块列表。

    - **oneOf**

      - oneOf 1

        - title: `Text content`

        - `type`: `string`

      - oneOf 2

        - title: `Array of content parts`

        - `type`: `array`

        - **数组元素**

          - 引用: [ResponseInputContentPart](#schema-response-input-content-part) (`#/components/schemas/ResponseInputContentPart`)

  - **`call_id`** (可选)

    用于 `function_call` / `function_call_output` / `custom_tool_call` / `custom_tool_call_output` / `tool_search_call` / `tool_search_output` item。将工具调用与其结果配对的 ID。必须非空且唯一。每个 `function_call` 必须有对应的 `function_call_output`；每个 `tool_search_output` 必须有对应的 `tool_search_call`。

    - `type`: `string`

  - **`name`** (可选)

    用于 `function_call` / `custom_tool_call` item。要调用的函数或 custom 工具的名称。

    - `type`: `string`

  - **`arguments`** (可选)

    用于 `function_call` item 时为调用函数的入参，格式为 JSON。用于 `tool_search_call` item 时为包含搜索参数的对象。

    - **oneOf**

      - oneOf 1

        - title: `JSON string`

        - `type`: `string`

      - oneOf 2

        - title: `JSON object`

        - `type`: `object`

        - **additionalProperties**

          - 数据结构: `true`

  - **`output`** (可选)

    用于 `function_call_output` / `custom_tool_call_output` item。工具调用的结果，可以是纯字符串或 `input_text` / `input_image` 内容块列表。

    - **oneOf**

      - oneOf 1

        - title: `Text output`

        - `type`: `string`

      - oneOf 2

        - title: `Array of content parts`

        - `type`: `array`

        - **数组元素**

          - 引用: [ResponseInputContentPart](#schema-response-input-content-part) (`#/components/schemas/ResponseInputContentPart`)

  - **`execution`** (可选)

    用于 `tool_search_call` / `tool_search_output` item。必须为 `client`。

    - `type`: `string`

    - `enum`: `["client"]`

  - **`tools`** (可选)

    用于 `tool_search_output` item。要加载的工具定义，格式与顶层 `tools` 相同。模型可以从输入的该位置起调用这些工具。

    - `type`: `array`

    - **数组元素**

      - 引用: [ResponseTool](#schema-response-tool) (`#/components/schemas/ResponseTool`)

### schema-response-tool

**ResponseTool** — `#/components/schemas/ResponseTool`

模型可能会调用的工具。`function` 定义一个函数工具——注意在 Responses API 格式中，`name` / `parameters` 等函数字段位于工具对象的顶层。`custom` 定义 custom 工具，仅支持 `{"type": "custom", "name": "apply_patch"}`，其他名称会返回 `400` 错误。`web_search` 启用服务端网页搜索，在 `deepseek-v4-pro` 下支持。`tool_search` 启用客户端执行的工具搜索，在 `deepseek-flash` 下支持。`deepseek_web_search` 与 `deepseek_read_url` 是联网工具，不能与 `web_search` 同时声明，详见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#responses-api) 与[延迟加载工具](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md#deferred-tool-loading)。

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    工具类型：`function`、`custom`（仅 `apply_patch`）、`web_search`（仅 `deepseek-v4-pro`）、`tool_search`（仅 `deepseek-flash`，且 `execution` 为 `"client"`）、`deepseek_web_search` 或 `deepseek_read_url`。

    - `type`: `string`

    - `enum`: `["function","custom","web_search","tool_search","deepseek_web_search","deepseek_read_url"]`

  - **`name`** (可选)

    用于 `function` / `custom` 工具。工具的名称。对于函数工具，必须非空、不超过 128 个字符、匹配 `^[a-zA-Z0-9_-]+$`，且所有工具的名称必须唯一。对于 custom 工具，必须为 `apply_patch`。

    - `type`: `string`

  - **`description`** (可选)

    用于 `function` 工具，也可用于 `tool_search`。工具功能的描述，供模型理解何时以及如何调用它。

    - `type`: `string`

  - **`parameters`** (可选)

    - 引用: [FunctionParameters](#schema-function-parameters) (`#/components/schemas/FunctionParameters`)

  - **`execution`** (可选)

    用于 `tool_search` 工具。必须为 `client`：由客户端执行搜索，并在 `tool_search_output` 输入 item 中返回搜索到的工具。不支持服务端执行的工具搜索。

    - `type`: `string`

    - `enum`: `["client"]`

### schema-response-output-item

**ResponseOutputItem** — `#/components/schemas/ResponseOutputItem`

模型生成的输出 item。`message` item 承载模型回复文本，`reasoning` item 承载思维链，`function_call` item 表示函数调用，`custom_tool_call` item 表示 custom 工具调用（如 `apply_patch`），`web_search_call` item 表示服务端网页搜索（仅 `deepseek-v4-pro`），`tool_search_call` item 表示客户端执行的工具搜索（仅 `deepseek-flash`）。使用联网工具时，每次工具调用都是一个 `web_search_call` item，并带扩展字段 `kind`、`page`、`signature` 与 `error`。

- `type`: `object`

- **字段**

  - **`type`** (可选)

    输出 item 的类型：`message` / `reasoning` / `function_call` / `custom_tool_call` / `web_search_call` / `tool_search_call`。

    - `type`: `string`

    - `enum`: `["message","reasoning","function_call","custom_tool_call","web_search_call","tool_search_call"]`

  - **`id`** (可选)

    输出 item 的唯一 ID。

    - `type`: `string`

  - **`status`** (可选)

    输出 item 的状态。

    - `type`: `string`

    - `enum`: `["in_progress","completed","incomplete"]`

  - **`role`** (可选)

    用于 `message` item。其值恒为 `assistant`。

    - `type`: `string`

    - `enum`: `["assistant"]`

  - **`content`** (可选)

    用于 `message` item 时为 `output_text` 内容块列表。用于 `reasoning` item 时为 `reasoning_text` 内容块列表，以明文承载思维链内容。

    - `type`: `array`

    - **数组元素**

      - `type`: `object`

      - **字段**

        - **`type`** (可选)

          - `type`: `string`

          - `enum`: `["output_text","reasoning_text"]`

        - **`text`** (可选)

          - `type`: `string`

  - **`call_id`** (可选)

    用于 `function_call` / `custom_tool_call` / `tool_search_call` item。将工具结果回传给 API 时使用的标识符。

    - `type`: `string`

  - **`name`** (可选)

    用于 `function_call` / `custom_tool_call` item。要调用的函数或 custom 工具的名称。

    - `type`: `string`

  - **`arguments`** (可选)

    用于 `function_call` item 时为模型生成的调用函数的入参，格式为 JSON。请注意，模型并不总是生成有效的 JSON，且可能会虚构出您的函数模式中未定义的参数。在调用函数之前，请在您的代码中验证这些入参是否有效。用于 `tool_search_call` item 时为包含搜索参数的对象。

    - **oneOf**

      - oneOf 1

        - title: `JSON string`

        - `type`: `string`

      - oneOf 2

        - title: `JSON object`

        - `type`: `object`

        - **additionalProperties**

          - 数据结构: `true`

  - **`execution`** (可选)

    用于 `tool_search_call` item。其值恒为 `client`。

    - `type`: `string`

    - `enum`: `["client"]`

  - **`kind`** (可选)

    - 引用: [AnthropicDeepSeekWebToolsKind](#schema-anthropic-deep-seek-web-tools-kind) (`#/components/schemas/AnthropicDeepSeekWebToolsKind`)

  - **`action`** (可选)

    用于 `web_search_call` item。`type` 为 `search`（带 `queries` 与 `sources`）、`open_page`（带 `url`）或 `find_in_page`（带 `url` 与 `pattern`）。使用联网工具时，`sources` 的每个元素还带有用于展示的 `title`、`snippet`、`site_name`、`site_icon` 与 `published_at`。

    - `type`: `object`

  - **`page`** (可选)

    DeepSeek 扩展字段，用于打开或阅读了网页的 `web_search_call` item：`url`、`title` 与 `published_at`。不返回网页正文。

    - `type`: `object`

  - **`signature`** (可选)

    DeepSeek 扩展字段，用于成功的 `read_link` 调用，是加密后的网页。请原样回传，网页才会拼回上下文。

    - `type`: `string`

  - **`error`** (可选)

    DeepSeek 扩展字段，用于失败的 `web_search_call` item（`status` 为 `failed`）。`code` 为 `unavailable`、`url_not_accessible` 或 `url_not_allowed`。

    - `type`: `object`

### schema-response-usage

**ResponseUsage** — `#/components/schemas/ResponseUsage`

该响应的 token 和服务端工具用量统计信息。流式响应的初始事件中为 null，请读取最终响应的 usage。

- `type`: `object`

- `nullable`: `true`

- `required`: `["input_tokens","output_tokens","total_tokens"]`

- **字段**

  - **`input_tokens`** (必填)

    输入 token 数。

    - `type`: `integer`

  - **`input_tokens_details`** (可选)

    输入 token 的细分信息。

    - `type`: `object`

    - **字段**

      - **`cached_tokens`** (可选)

        命中上下文缓存的输入 token 数。参考[上下文硬盘缓存](https://api-docs.deepseek.com/zh-cn/guides/kv_cache.md)。

        - `type`: `integer`

  - **`output_tokens`** (必填)

    输出 token 数。

    - `type`: `integer`

  - **`output_tokens_details`** (可选)

    输出 token 的细分信息。

    - `type`: `object`

    - **字段**

      - **`reasoning_tokens`** (可选)

        模型生成的思维链 token 数。

        - `type`: `integer`

      - **`safety_tokens`** (可选)

        DeepSeek 扩展字段。安全审核产生的 token 数，已包含在 `output_tokens` 中。仅在 `safety_check` 为 `high` 时返回。

        - `type`: `integer`

        - `minimum`: `0`

  - **`total_tokens`** (必填)

    该请求使用的 token 总数（输入 + 输出）。

    - `type`: `integer`

  - **`server_tool_use`** (可选)

    - title: `服务端工具用量`

    成功的服务端网页搜索和抓取次数，与 token 用量分别统计。仅在其中一项计数大于零时返回，否则省略整个字段。返回时各个子字段均存在。流式响应中，请从终止事件 response.completed、response.incomplete 或 response.failed 的 response.usage 读取。这些计数是累计值，不是增量。详见[服务端工具用量](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md#server-tool-usage)。

    - `type`: `object`

    - `required`: `["tool_search","tool_fetch"]`

    - **字段**

      - **`tool_search`** (必填)

        成功的网页搜索查询次数。一次搜索含多个查询时可能累计多次。

        - `type`: `integer`

        - `minimum`: `0`

      - **`tool_fetch`** (必填)

        通过 open\_page 或 find\_in\_page 成功抓取网页的次数。使用联网工具时，页内查找不计入。

        - `type`: `integer`

        - `minimum`: `0`

      - **`tool_image_search`** (可选)

        使用联网工具时返回。成功的图片搜索次数。

        - `type`: `integer`

        - `minimum`: `0`

    **示例**

    ```json
    {
      "tool_search": 1,
      "tool_fetch": 0
    }
    ```

### schema-response-input-content-part

**ResponseInputContentPart** — `#/components/schemas/ResponseInputContentPart`

- **oneOf**

  - oneOf 1

    - 引用: [ResponseInputTextContentPart](#schema-response-input-text-content-part) (`#/components/schemas/ResponseInputTextContentPart`)

  - oneOf 2

    - 引用: [ResponseInputImageContentPart](#schema-response-input-image-content-part) (`#/components/schemas/ResponseInputImageContentPart`)

  - oneOf 3

    - 引用: [ResponseInputFileContentPart](#schema-response-input-file-content-part) (`#/components/schemas/ResponseInputFileContentPart`)

  - oneOf 4

    - 引用: [ResponseInputReasoningTextContentPart](#schema-response-input-reasoning-text-content-part) (`#/components/schemas/ResponseInputReasoningTextContentPart`)

### schema-function-parameters

**FunctionParameters** — `#/components/schemas/FunctionParameters`

function 的输入参数，以 JSON Schema 对象描述。请参阅[Tool Calls 指南](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md)获取示例，并参阅[JSON Schema 参考](https://json-schema.org/understanding-json-schema/)了解有关格式的文档。省略 `parameters` 会定义一个参数列表为空的 function。

- `type`: `object`

- **additionalProperties**

  - 数据结构: `true`

### schema-anthropic-deep-seek-web-tools-kind

**AnthropicDeepSeekWebToolsKind** — `#/components/schemas/AnthropicDeepSeekWebToolsKind`

- title: `联网工具能力`

DeepSeek 扩展字段，出现在联网工具产生的块上：`search` 表示联网搜索，`deep_search` 表示深度思考搜索，`read_link` 表示阅读用户消息中的链接，`image_search` 与 `deep_image_search`（深度思考搜索中）表示图片搜索。回传时请原样保留。

- `type`: `string`

- `enum`: `["search","deep_search","read_link","image_search","deep_image_search"]`

### schema-response-input-text-content-part

**ResponseInputTextContentPart** — `#/components/schemas/ResponseInputTextContentPart`

- title: `文本内容块`

- `type`: `object`

- `required`: `["type","text"]`

- **字段**

  - **`type`** (必填)

    内容块的类型。

    - `type`: `string`

    - `enum`: `["input_text","output_text"]`

  - **`text`** (必填)

    文本内容。

    - `type`: `string`

### schema-response-input-image-content-part

**ResponseInputImageContentPart** — `#/components/schemas/ResponseInputImageContentPart`

- title: `图片内容块`

图片内容块。会作为真实图片处理。可以出现在 `user` / `system` / `developer` 消息 item 以及 `function_call_output` / `custom_tool_call_output` item 的 `output` 中；`assistant` 消息中的图片将返回 `400` 错误。

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    内容块的类型，此场景下为 `input_image`。

    - `type`: `string`

    - `enum`: `["input_image"]`

  - **`image_url`** (可选)

    图片来源，可以是图片的 `http(s)` URL（最多 8192 个字符）或 base64 编码的 data URL（`data:image/jpeg;base64,...`）。支持的格式：JPEG、PNG、GIF、WebP。与 `file_id` 互斥：两者都不传返回 `400` 错误（"input\_image must have image\_url or file\_id"），两者都传返回 `400` 错误（"input\_image cannot have both image\_url and file\_id"）。

    - `type`: `string`

  - **`detail`** (可选)

    控制图片的处理方式。`low` 将图片缩小到 512x512（更快、更省 token）；`high`、`original` 与 `auto` 保留原图。设置 `file_id` 时该字段被忽略。

    - `type`: `string`

    - `enum`: `["low","high","original","auto"]`

  - **`file_id`** (可选)

    通过 [Files API](https://api-docs.deepseek.com/zh-cn/guides/files_api.md) 上传的图片文件 ID，形如 `file-api-...`。与 `image_url` 互斥；设置 `file_id` 时 `detail` 被忽略。

    - `type`: `string`

### schema-response-input-file-content-part

**ResponseInputFileContentPart** — `#/components/schemas/ResponseInputFileContentPart`

- title: `文件内容块`

引用通过 Files API 上传的文件。可以出现在 `user` 消息 item 中。详见 [文件解析指南](https://api-docs.deepseek.com/zh-cn/guides/document_parsing.md#document-qa)。

- `type`: `object`

- `required`: `["type","file_id"]`

- **字段**

  - **`type`** (必填)

    内容块的类型，此场景下为 `input_file`。

    - `type`: `string`

    - `enum`: `["input_file"]`

  - **`file_id`** (必填)

    已上传文件的 ID，形如 `file-api-...`。

    - `type`: `string`

### schema-response-input-reasoning-text-content-part

**ResponseInputReasoningTextContentPart** — `#/components/schemas/ResponseInputReasoningTextContentPart`

- title: `推理文本内容块`

- `type`: `object`

- `required`: `["type","text"]`

- **字段**

  - **`type`** (必填)

    内容块的类型，此场景下为 `reasoning_text`。

    - `type`: `string`

    - `enum`: `["reasoning_text"]`

  - **`text`** (必填)

    思维链文本内容。

    - `type`: `string`
# Messages API

以 Anthropic Messages API 格式创建模型响应。

每次请求都需要在 `messages` 中提供对话历史。Anthropic SDK 的 `base_url` 使用 `https://api.deepseek.com/anthropic`，SDK 会追加 `/v1/messages`。直接发送 HTTP 请求时，也可以使用兼容路径 `/anthropic/messages`。

支持通过 `x-api-key` 或 `Authorization: Bearer` 验证身份。同时提供两者时，优先使用 `Authorization`。模型映射、工具结果回传与兼容性细节请参考 [Anthropic API 指南](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md)。

兼容字段 `container`、`mcp_servers`、`service_tier` 和 `top_k` 会被忽略。

## 接口

```http
POST /anthropic/v1/messages
```

operationId: `createMessage`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**anthropicApiKey**

`x-api-key` (header)

```yaml
type: apiKey
in: header
name: x-api-key
```

### 验证方式 2

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 请求参数

**`anthropic-version`** (header) — 可选

Anthropic SDK 会自动发送此请求头，服务端目前会忽略它。

- `type`: `string`

**示例**

```json
"2023-06-01"
```

**`anthropic-beta`** (header) — 可选

通过 `source.type` 为 `file` 的图片引用已上传文件时，需包含 `files-api-2025-04-14`。此接口的其他请求无需提供。详见 [Files API 指南](https://api-docs.deepseek.com/zh-cn/guides/files_api.md#anthropic-compatible-files-api)。

- `type`: `string`

**示例**

```json
"files-api-2025-04-14"
```

## 请求体

**必填**

### application/json

- 引用: [CreateMessageRequest](#schema-create-message-request) (`#/components/schemas/CreateMessageRequest`)

## 响应

### 200 (No streaming)

OK，返回一个 `message` 对象。内容可能包含文本、思考与工具调用内容块。

#### application/json

- 引用: [AnthropicMessage](#schema-anthropic-message) (`#/components/schemas/AnthropicMessage`)

**示例**

```json
{
  "id": "e6ef6a63-a078-4f53-a73b-38c8d1d46310",
  "type": "message",
  "role": "assistant",
  "model": "deepseek-flash",
  "content": [{"type": "text", "text": "Hello!"}],
  "stop_reason": "end_turn",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 12,
    "cache_creation_input_tokens": 0,
    "cache_read_input_tokens": 0,
    "output_tokens": 3,
    "service_tier": "standard"
  }
}
```

### 200 (Streaming)

OK，依次返回 `message_start` → 内容块事件 → `message_delta` → `message_stop` SSE 事件。事件间可能穿插 `ping` 事件或保活注释。不会发送 `data: [DONE]`。工具输入的 JSON 片段需先拼接，在内容块结束后再解析。详见[流式输出](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md#streaming)。

在收到 `message_stop` 前连接关闭，表示响应不完整。流式输出开始后发生的错误可能直接终止连接，不一定发送 Anthropic `error` 事件。

#### text/event-stream

- `type`: `array`

- **数组元素**

  - 引用: [AnthropicMessageStreamEvent](#schema-anthropic-message-stream-event) (`#/components/schemas/AnthropicMessageStreamEvent`)

**示例**

```
event: message_start
data: {"type":"message_start","message":{"id":"e6ef6a63-a078-4f53-a73b-38c8d1d46310","type":"message","role":"assistant","model":"deepseek-flash","content":[],"stop_reason":null,"stop_sequence":null,"usage":{"input_tokens":12,"cache_creation_input_tokens":0,"cache_read_input_tokens":0,"output_tokens":0,"service_tier":"standard"}}}

event: content_block_start
data: {"type":"content_block_start","index":0,"content_block":{"type":"text","text":""}}

event: ping
data: {"type":"ping"}

event: content_block_delta
data: {"type":"content_block_delta","index":0,"delta":{"type":"text_delta","text":"Hello!"}}

event: content_block_stop
data: {"type":"content_block_stop","index":0}

event: message_delta
data: {"type":"message_delta","delta":{"stop_reason":"end_turn","stop_sequence":null},"usage":{"input_tokens":12,"cache_creation_input_tokens":0,"cache_read_input_tokens":0,"output_tokens":3,"service_tier":"standard"}}

event: message_stop
data: {"type":"message_stop"}
```

### 400 (Bad request)

无效请求，例如 `messages` 数组为空或工具结果未配对。错误使用 Anthropic 的结构 `{type: "error", error: {type, message}}`，其中 `error.type` 与 HTTP 状态码对应：`invalid_request_error`（400、422）、`authentication_error`（401）、`billing_error`（402）、`permission_error`（403）、`not_found_error`（404）、`request_too_large`（413）、`rate_limit_error`（429）、`timeout_error`（408、504）、`overloaded_error`（503）、`api_error`（500 及其他）。各状态码的原因请参考[错误码](https://api-docs.deepseek.com/zh-cn/quick_start/error_codes.md)。

#### application/json

- 引用: [AnthropicErrorResponse](#schema-anthropic-error-response) (`#/components/schemas/AnthropicErrorResponse`)

**示例**

```json
{
  "type": "error",
  "error": {
    "type": "invalid_request_error",
    "message": "messages: at least one message is required"
  }
}
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
curl --silent --show-error --max-time 60 "https://api.deepseek.com/anthropic/v1/messages" \
  --header "x-api-key: ${DEEPSEEK_API_KEY}" \
  --header "anthropic-version: 2023-06-01" \
  --header "Content-Type: application/json" \
  --data '{
  "model": "deepseek-flash",
  "messages": [{"role": "user", "content": "Say hello."}],
  "max_tokens": 32,
  "thinking": {"type": "disabled"},
  "stream": false
}'
```

### Python — Anthropic SDK

```python
# Install the SDK first: pip install anthropic
# Set DEEPSEEK_API_KEY to your API key before running this example.
import os
from anthropic import Anthropic

client = Anthropic(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com/anthropic",
    timeout=60.0,
)

message = client.messages.create(
    model="deepseek-flash",
    messages=[{"role": "user", "content": "Say hello."}],
    max_tokens=32,
    thinking={"type": "disabled"},
    stream=False,
)
print(message.model_dump_json(indent=2))
```

## 引用的数据结构

### schema-create-message-request

**CreateMessageRequest** — `#/components/schemas/CreateMessageRequest`

使用 Anthropic Messages 格式生成下一条 assistant 消息。兼容字段 `container`、`mcp_servers`、`service_tier` 和 `top_k` 会被忽略。完整兼容性说明见 [Anthropic API 指南](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md)。

- `type`: `object`

- `required`: `["model","messages"]`

- **字段**

  - **`model`** (必填)

    要使用的模型 ID，可使用 `deepseek-flash` 或 `deepseek-v4-pro`。也接受 Claude 模型名称别名：`claude-opus*` 映射为 `deepseek-v4-pro`，其它 `claude*` 名称映射为 `deepseek-flash`。详见 [Anthropic API 指南](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md)。

    - `type`: `string`

    **示例**

    ```json
    "deepseek-flash"
    ```

  - **`messages`** (必填)

    对话历史。至少包含 1 条消息。该 API 是无状态的，每次请求都需要传入本轮所需的历史消息。系统提示词使用顶层 `system` 字段；对话轮次之间也可以出现 `system` 消息，其内容可以包含 `tool_addition` 块，用来按需加载工具。工具调用后继续对话时，请回传完整的 assistant 内容（包括思考块和工具调用块），随后传入对应的工具结果。服务端可能根据工具调用 ID 恢复遗漏的思考内容，需要恢复但无法恢复时返回 `400`。为保证回传可靠性，请保留完整内容。

    - `type`: `array`

    - `minItems`: `1`

    - **数组元素**

      - 引用: [AnthropicMessageParam](#schema-anthropic-message-param) (`#/components/schemas/AnthropicMessageParam`)

  - **`system`** (可选)

    - 引用: [AnthropicSystemContent](#schema-anthropic-system-content) (`#/components/schemas/AnthropicSystemContent`)

  - **`max_tokens`** (可选)

    请求的输出 token 上限，包括思考 token。HTTP API 中该字段可选，Anthropic SDK 则要求提供。默认值和有效上限取决于模型、思考模式与推理强度。超过模型上限的值会被截到上限，且输入与输出总长度不能超过上下文窗口。对于思考模式下的特定 Claude Code 或 OpenCode 主 Agent 请求，兼容处理可能在模型和上下文限制内将有效上限提高到请求值以上。详见[模型 & 价格](https://api-docs.deepseek.com/zh-cn/quick_start/pricing.md)。

    - `type`: `integer`

    - `minimum`: `1`

    - `nullable`: `true`

    **示例**

    ```json
    4096
    ```

  - **`stream`** (可选)

    设为 `true` 时，以带事件名称的 SSE 返回结果，并以 `message_stop` 结束，不发送 `data: [DONE]`。否则返回一个完整的消息对象。

    - `type`: `boolean`

    - `nullable`: `true`

    - `default`: `false`

  - **`thinking`** (可选)

    - 引用: [AnthropicThinkingConfig](#schema-anthropic-thinking-config) (`#/components/schemas/AnthropicThinkingConfig`)

  - **`output_config`** (可选)

    - 引用: [AnthropicOutputConfig](#schema-anthropic-output-config) (`#/components/schemas/AnthropicOutputConfig`)

  - **`tools`** (可选)

    模型可使用的工具，支持客户端定义的工具、服务端网页搜索工具，以及服务端工具 `deepseek_web_search` 与 `deepseek_read_url`。客户端工具可以设置 `defer_loading`，让工具定义在加载前不进入 prompt。工具名称必须唯一，空数组等同于未提供工具。`cache_control` 会被忽略。详见[延迟加载工具](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md#deferred-tool-loading)。

    - `type`: `array`

    - `nullable`: `true`

    - **数组元素**

      - 引用: [AnthropicTool](#schema-anthropic-tool) (`#/components/schemas/AnthropicTool`)

  - **`tool_choice`** (可选)

    - 引用: [AnthropicToolChoice](#schema-anthropic-tool-choice) (`#/components/schemas/AnthropicToolChoice`)

  - **`stop_sequences`** (可选)

    最多 16 个非空停止字符串，每个字符串不能超过 512 字节（UTF-8 编码）。匹配到其中一个字符串时，`stop_reason` 为 `stop_sequence`，`stop_sequence` 返回匹配的字符串。

    - `type`: `array`

    - `nullable`: `true`

    - `maxItems`: `16`

    - **数组元素**

      - `type`: `string`

      - `minLength`: `1`

  - **`temperature`** (可选)

    采样温度，范围为 0 到 2。较高的值使输出更多样。思考模式下固定为 1，传入的值不生效。通常建议只调整此参数或 `top_p` 中的一个。

    - `type`: `number`

    - `nullable`: `true`

    - `minimum`: `0`

    - `maximum`: `2`

    - `default`: `1`

  - **`top_p`** (可选)

    核采样概率，需大于 0 且不超过 1。`deepseek-flash` 在思考模式下默认为 1，小于 0.95 的值按 0.95 处理；非思考模式固定为 1。`deepseek-v4-pro` 在思考模式下启用工具时固定为 0.95，否则固定为 1，传入值被忽略；非思考模式使用传入值，默认为 1。将 `tool_choice` 设为 `{"type":"none"}` 会禁用工具调用。

    - `type`: `number`

    - `nullable`: `true`

    - `minimum`: `0`

    - `exclusiveMinimum`: `true`

    - `maximum`: `1`

    **示例**

    ```json
    1
    ```

  - **`metadata`** (可选)

    - 引用: [AnthropicMetadata](#schema-anthropic-metadata) (`#/components/schemas/AnthropicMetadata`)

  - **`safety_check`** (可选)

    DeepSeek 扩展字段。`level` 设为 `high` 时开启基础风控，审核模型的输入与输出。详见 [模型内容安全指南](https://api-docs.deepseek.com/zh-cn/guides/safety.md)。

    - `type`: `object`

    - `nullable`: `true`

    - `required`: `["level"]`

    - **字段**

      - **`level`** (必填)

        `high`：开启基础风控。`low`：默认检查，与不传 `safety_check` 相同。

        - `type`: `string`

        - `enum`: `["low","high"]`

  - **`title`** (可选)

    DeepSeek 扩展字段。传入 `{"enabled": true}`，响应会带上简短的会话标题。详见 [会话标题指南](https://api-docs.deepseek.com/zh-cn/guides/conversation_title.md)。

    - `type`: `object`

    - `nullable`: `true`

    - `required`: `["enabled"]`

    - **字段**

      - **`enabled`** (必填)

        是否返回会话标题。

        - `type`: `boolean`

    - **additionalProperties**

      - 数据结构: `false`

### schema-anthropic-message

**AnthropicMessage** — `#/components/schemas/AnthropicMessage`

- title: `消息`

- `type`: `object`

- `required`: `["id","type","role","model","content","stop_reason","stop_sequence","usage"]`

- **字段**

  - **`id`** (必填)

    此消息的唯一标识符。

    - `type`: `string`

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["message"]`

  - **`role`** (必填)

    - `type`: `string`

    - `enum`: `["assistant"]`

  - **`model`** (必填)

    请求中提供的模型标识符。使用 Claude 兼容模型名时，响应保留该名称。

    - `type`: `string`

  - **`content`** (必填)

    生成的内容块。在下一次请求中回传此 assistant 轮次时，请保留完整内容。

    - `type`: `array`

    - **数组元素**

      - 引用: [AnthropicMessageOutputBlock](#schema-anthropic-message-output-block) (`#/components/schemas/AnthropicMessageOutputBlock`)

  - **`stop_reason`** (必填)

    生成停止的原因：自然结束、达到输出上限、命中停止序列、调用客户端工具或内容过滤。在 message\_start 中为 null。

    - `type`: `string`

    - `nullable`: `true`

    - `enum`: `["end_turn","max_tokens","stop_sequence","tool_use","refusal",null]`

  - **`stop_sequence`** (必填)

    命中的停止序列；未命中时为 null。

    - `type`: `string`

    - `nullable`: `true`

  - **`stop_details`** (可选)

    - 引用: [AnthropicStopDetails](#schema-anthropic-stop-details) (`#/components/schemas/AnthropicStopDetails`)

  - **`title`** (可选)

    DeepSeek 扩展字段。会话标题，只在请求开启了 `title` 且生成了标题时出现。与搜索结果、引用中的 `title` 无关。

    - `type`: `string`

  - **`usage`** (必填)

    - 引用: [AnthropicMessageUsage](#schema-anthropic-message-usage) (`#/components/schemas/AnthropicMessageUsage`)

### schema-anthropic-message-stream-event

**AnthropicMessageStreamEvent** — `#/components/schemas/AnthropicMessageStreamEvent`

- title: `消息流式事件`

正常消息事件的 event 名称与 JSON 的 type 相同。正常流以 message\_stop 结束。事件间可能穿插 ping 或保活注释；不会发送 data: \[DONE]。超时时可能返回一条包含 error 对象、没有事件名称的 data 事件，随后关闭连接。未收到 message\_stop 就中断的流是不完整的。

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicMessageStartEvent](#schema-anthropic-message-start-event) (`#/components/schemas/AnthropicMessageStartEvent`)

  - oneOf 2

    - 引用: [AnthropicContentBlockStartEvent](#schema-anthropic-content-block-start-event) (`#/components/schemas/AnthropicContentBlockStartEvent`)

  - oneOf 3

    - 引用: [AnthropicContentBlockDeltaEvent](#schema-anthropic-content-block-delta-event) (`#/components/schemas/AnthropicContentBlockDeltaEvent`)

  - oneOf 4

    - 引用: [AnthropicContentBlockStopEvent](#schema-anthropic-content-block-stop-event) (`#/components/schemas/AnthropicContentBlockStopEvent`)

  - oneOf 5

    - 引用: [AnthropicMessageDeltaEvent](#schema-anthropic-message-delta-event) (`#/components/schemas/AnthropicMessageDeltaEvent`)

  - oneOf 6

    - 引用: [AnthropicMessageStopEvent](#schema-anthropic-message-stop-event) (`#/components/schemas/AnthropicMessageStopEvent`)

  - oneOf 7

    - 引用: [AnthropicPingEvent](#schema-anthropic-ping-event) (`#/components/schemas/AnthropicPingEvent`)

### schema-anthropic-error-response

**AnthropicErrorResponse** — `#/components/schemas/AnthropicErrorResponse`

Anthropic 兼容接口的错误。

- `type`: `object`

- `required`: `["type","error"]`

- **字段**

  - **`type`** (必填)

    固定为 `error`。

    - `type`: `string`

    - `enum`: `["error"]`

  - **`error`** (必填)

    - `type`: `object`

    - `required`: `["type","message"]`

    - **字段**

      - **`type`** (必填)

        错误类型，例如 `invalid_request_error`、`rate_limit_error`。

        - `type`: `string`

      - **`message`** (必填)

        错误说明。

        - `type`: `string`

### schema-anthropic-message-param

**AnthropicMessageParam** — `#/components/schemas/AnthropicMessageParam`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicUserMessage](#schema-anthropic-user-message) (`#/components/schemas/AnthropicUserMessage`)

  - oneOf 2

    - 引用: [AnthropicAssistantMessage](#schema-anthropic-assistant-message) (`#/components/schemas/AnthropicAssistantMessage`)

  - oneOf 3

    - 引用: [AnthropicSystemMessage](#schema-anthropic-system-message) (`#/components/schemas/AnthropicSystemMessage`)

  - oneOf 4

    - 引用: [AnthropicLatestReminderMessage](#schema-anthropic-latest-reminder-message) (`#/components/schemas/AnthropicLatestReminderMessage`)

### schema-anthropic-system-content

**AnthropicSystemContent** — `#/components/schemas/AnthropicSystemContent`

系统提示词，仅支持字符串、文本块数组或 `null`。

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicTextContent](#schema-anthropic-text-content) (`#/components/schemas/AnthropicTextContent`)

  - oneOf 2

    - 引用: [AnthropicSystemBlocks](#schema-anthropic-system-blocks) (`#/components/schemas/AnthropicSystemBlocks`)

  - oneOf 3

    - 引用: [AnthropicNullValue](#schema-anthropic-null-value) (`#/components/schemas/AnthropicNullValue`)

### schema-anthropic-thinking-config

**AnthropicThinkingConfig** — `#/components/schemas/AnthropicThinkingConfig`

- title: `思考配置`

控制思考模式。显式设置的 `thinking.type` 在选择模式时优先于 `output_config.effort`。省略时由 `effort` 决定模式；两者均未设置时，`deepseek-flash` 和 `deepseek-v4-pro` 默认开启思考。

- `type`: `object`

- `required`: `["type"]`

- `nullable`: `true`

- **字段**

  - **`type`** (必填)

    `enabled` 开启思考，`disabled` 关闭思考；`adaptive` 按 `enabled` 处理。

    - `type`: `string`

    - `enum`: `["enabled","disabled","adaptive"]`

  - **`budget_tokens`** (可选)

    兼容字段，会被忽略，不会设置思考 token 预算。

    - `type`: `integer`

    - `minimum`: `0`

    - `nullable`: `true`

### schema-anthropic-output-config

**AnthropicOutputConfig** — `#/components/schemas/AnthropicOutputConfig`

- title: `输出配置`

输出配置。目前仅支持 `effort`，`format` 等输出格式设置会被忽略。

- `type`: `object`

- `nullable`: `true`

- **字段**

  - **`effort`** (可选)

    控制思考模式与推理强度。`none` 关闭思考，但显式的 `thinking.type` 可以重新开启。`low`、`high` 和 `max` 开启思考，默认强度为 `high`。兼容别名：`minimal` 映射为 `low`，`medium` 和 `xhigh` 均映射为 `high`，`ultra` 映射为 `max`。显式设置的 `thinking.type` 决定是否开启思考。

    - `type`: `string`

    - `enum`: `["none","minimal","low","medium","high","xhigh","ultra","max",null]`

    - `nullable`: `true`

### schema-anthropic-tool

**AnthropicTool** — `#/components/schemas/AnthropicTool`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicClientTool](#schema-anthropic-client-tool) (`#/components/schemas/AnthropicClientTool`)

  - oneOf 2

    - 引用: [AnthropicWebSearchTool](#schema-anthropic-web-search-tool) (`#/components/schemas/AnthropicWebSearchTool`)

  - oneOf 3

    - 引用: [AnthropicDeepSeekWebSearchTool](#schema-anthropic-deep-seek-web-search-tool) (`#/components/schemas/AnthropicDeepSeekWebSearchTool`)

  - oneOf 4

    - 引用: [AnthropicDeepSeekReadUrlTool](#schema-anthropic-deep-seek-read-url-tool) (`#/components/schemas/AnthropicDeepSeekReadUrlTool`)

### schema-anthropic-tool-choice

**AnthropicToolChoice** — `#/components/schemas/AnthropicToolChoice`

控制工具选择，默认为 `auto`。`any` 按 `auto` 处理，不强制调用工具。指定客户端工具需要使用非思考模式。`disable_parallel_tool_use` 会被忽略。

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicToolChoiceAuto](#schema-anthropic-tool-choice-auto) (`#/components/schemas/AnthropicToolChoiceAuto`)

  - oneOf 2

    - 引用: [AnthropicToolChoiceAny](#schema-anthropic-tool-choice-any) (`#/components/schemas/AnthropicToolChoiceAny`)

  - oneOf 3

    - 引用: [AnthropicToolChoiceNamed](#schema-anthropic-tool-choice-named) (`#/components/schemas/AnthropicToolChoiceNamed`)

  - oneOf 4

    - 引用: [AnthropicToolChoiceNone](#schema-anthropic-tool-choice-none) (`#/components/schemas/AnthropicToolChoiceNone`)

  - oneOf 5

    - 引用: [AnthropicNullValue](#schema-anthropic-null-value) (`#/components/schemas/AnthropicNullValue`)

### schema-anthropic-metadata

**AnthropicMetadata** — `#/components/schemas/AnthropicMetadata`

- title: `元数据`

请求元数据。仅支持 `user_id`，其它元数据字段会被忽略。

- `type`: `object`

- `nullable`: `true`

- **字段**

  - **`user_id`** (可选)

    自定义终端用户标识。建议仅使用英文字母、数字、下划线（`_`）和连字符（`-`）。UTF-8 编码后不得超过 512 字节。请勿包含个人隐私信息。详见[限流与隔离](https://api-docs.deepseek.com/zh-cn/quick_start/rate_limit.md)。

    - `type`: `string`

    - `nullable`: `true`

### schema-anthropic-message-output-block

**AnthropicMessageOutputBlock** — `#/components/schemas/AnthropicMessageOutputBlock`

- title: `输出内容块`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicTextBlock](#schema-anthropic-text-block) (`#/components/schemas/AnthropicTextBlock`)

  - oneOf 2

    - 引用: [AnthropicOutputThinkingBlock](#schema-anthropic-output-thinking-block) (`#/components/schemas/AnthropicOutputThinkingBlock`)

  - oneOf 3

    - 引用: [AnthropicToolUseBlock](#schema-anthropic-tool-use-block) (`#/components/schemas/AnthropicToolUseBlock`)

  - oneOf 4

    - 引用: [AnthropicOutputServerToolUseBlock](#schema-anthropic-output-server-tool-use-block) (`#/components/schemas/AnthropicOutputServerToolUseBlock`)

  - oneOf 5

    - 引用: [AnthropicWebSearchToolResultBlock](#schema-anthropic-web-search-tool-result-block) (`#/components/schemas/AnthropicWebSearchToolResultBlock`)

  - oneOf 6

    - 引用: [AnthropicWebFetchToolResultBlock](#schema-anthropic-web-fetch-tool-result-block) (`#/components/schemas/AnthropicWebFetchToolResultBlock`)

### schema-anthropic-stop-details

**AnthropicStopDetails** — `#/components/schemas/AnthropicStopDetails`

- title: `停止详情`

模型内容安全审核拒答时（`stop_reason` 为 `refusal`）出现。详见 [模型内容安全指南](https://api-docs.deepseek.com/zh-cn/guides/safety.md#handling-refusals)。

- `type`: `object`

- `nullable`: `true`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["refusal"]`

  - **`category`** (可选)

    恒为 `null`。

    - `type`: `string`

    - `nullable`: `true`

  - **`explanation`** (可选)

    请求中的图片未通过审核时，指出被拦截的图片；其余情况为 `null`。

    - `type`: `string`

    - `nullable`: `true`

### schema-anthropic-message-usage

**AnthropicMessageUsage** — `#/components/schemas/AnthropicMessageUsage`

- title: `消息用量`

- `type`: `object`

- `required`: `["input_tokens","cache_creation_input_tokens","cache_read_input_tokens","output_tokens","service_tier"]`

- **字段**

  - **`input_tokens`** (必填)

    未命中上下文缓存的输入 token 数。总输入 token 数为 input\_tokens + cache\_read\_input\_tokens + cache\_creation\_input\_tokens。

    - `type`: `integer`

    - `minimum`: `0`

  - **`cache_creation_input_tokens`** (必填)

    固定为 0。不使用 Anthropic 式的缓存创建机制；上下文缓存由服务端自动管理。

    - `type`: `integer`

    - `enum`: `[0]`

  - **`cache_read_input_tokens`** (必填)

    命中上下文缓存的输入 token 数。

    - `type`: `integer`

    - `minimum`: `0`

  - **`output_tokens`** (必填)

    生成的输出 token 数，开启思考时包含思考 token。在 message\_delta 中为累计值，而非增量。

    - `type`: `integer`

    - `minimum`: `0`

  - **`output_tokens_details`** (可选)

    - title: `输出 token 明细`

    `output_tokens` 的明细。开启思考或 `safety_check` 为 `high` 时返回。

    - `type`: `object`

    - **字段**

      - **`thinking_tokens`** (可选)

        思考 token 数，已包含在 `output_tokens` 中。

        - `type`: `integer`

        - `minimum`: `0`

      - **`safety_tokens`** (可选)

        DeepSeek 扩展字段。安全审核产生的 token 数，已包含在 `output_tokens` 中。仅在 `safety_check` 为 `high` 时返回。

        - `type`: `integer`

        - `minimum`: `0`

  - **`service_tier`** (必填)

    - `type`: `string`

    - `enum`: `["standard"]`

  - **`server_tool_use`** (可选)

    - title: `服务端工具用量`

    服务端网页搜索与抓取次数，与 token 用量分别统计。仅在其中一项计数大于零时返回，否则省略整个字段。返回时各个子字段均存在。非流式响应读取最终消息的 usage，流式响应读取最后的 message\_delta.usage。这些计数是累计值，不是增量。详见[服务端工具用量](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md#server-tool-usage)。

    - `type`: `object`

    - `required`: `["web_search_requests","tool_search"]`

    - **字段**

      - **`web_search_requests`** (必填)

        服务端网页搜索尝试次数，包括失败和超过 `max_uses` 限制的尝试。

        - `type`: `integer`

        - `minimum`: `0`

      - **`tool_search`** (必填)

        成功且返回非空结果的服务端网页搜索次数。

        - `type`: `integer`

        - `minimum`: `0`

      - **`web_fetch_requests`** (可选)

        使用联网工具时返回。响应中抓取结果块的数量（含错误块），仅供展示。

        - `type`: `integer`

        - `minimum`: `0`

      - **`tool_fetch`** (可选)

        使用联网工具时返回。网页抓取次数。

        - `type`: `integer`

        - `minimum`: `0`

      - **`tool_image_search`** (可选)

        使用联网工具时返回。图片搜索次数。

        - `type`: `integer`

        - `minimum`: `0`

    **示例**

    ```json
    {
      "web_search_requests": 1,
      "tool_search": 1
    }
    ```

### schema-anthropic-message-start-event

**AnthropicMessageStartEvent** — `#/components/schemas/AnthropicMessageStartEvent`

- title: `message_start`

- `type`: `object`

- `required`: `["type","message"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["message_start"]`

  - **`message`** (必填)

    - 引用: [AnthropicMessage](#schema-anthropic-message) (`#/components/schemas/AnthropicMessage`)

### schema-anthropic-content-block-start-event

**AnthropicContentBlockStartEvent** — `#/components/schemas/AnthropicContentBlockStartEvent`

- title: `content_block_start`

- `type`: `object`

- `required`: `["type","index","content_block"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["content_block_start"]`

  - **`index`** (必填)

    内容块的索引，从 0 开始。

    - `type`: `integer`

    - `minimum`: `0`

  - **`content_block`** (必填)

    - 引用: [AnthropicMessageOutputBlock](#schema-anthropic-message-output-block) (`#/components/schemas/AnthropicMessageOutputBlock`)

### schema-anthropic-content-block-delta-event

**AnthropicContentBlockDeltaEvent** — `#/components/schemas/AnthropicContentBlockDeltaEvent`

- title: `content_block_delta`

- `type`: `object`

- `required`: `["type","index","delta"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["content_block_delta"]`

  - **`index`** (必填)

    内容块的索引，从 0 开始。

    - `type`: `integer`

    - `minimum`: `0`

  - **`delta`** (必填)

    - 引用: [AnthropicContentBlockDelta](#schema-anthropic-content-block-delta) (`#/components/schemas/AnthropicContentBlockDelta`)

### schema-anthropic-content-block-stop-event

**AnthropicContentBlockStopEvent** — `#/components/schemas/AnthropicContentBlockStopEvent`

- title: `content_block_stop`

- `type`: `object`

- `required`: `["type","index"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["content_block_stop"]`

  - **`index`** (必填)

    内容块的索引，从 0 开始。

    - `type`: `integer`

    - `minimum`: `0`

### schema-anthropic-message-delta-event

**AnthropicMessageDeltaEvent** — `#/components/schemas/AnthropicMessageDeltaEvent`

- title: `message_delta`

- `type`: `object`

- `required`: `["type","delta","usage"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["message_delta"]`

  - **`delta`** (必填)

    - title: `停止信息`

    - `type`: `object`

    - `required`: `["stop_reason","stop_sequence"]`

    - **字段**

      - **`stop_reason`** (必填)

        生成停止的最终原因。

        - `type`: `string`

        - `nullable`: `false`

        - `enum`: `["end_turn","max_tokens","stop_sequence","tool_use","refusal"]`

      - **`stop_sequence`** (必填)

        命中的停止序列；未命中时为 null。

        - `type`: `string`

        - `nullable`: `true`

      - **`stop_details`** (可选)

        - 引用: [AnthropicStopDetails](#schema-anthropic-stop-details) (`#/components/schemas/AnthropicStopDetails`)

      - **`title`** (可选)

        DeepSeek 扩展字段。会话标题，只在请求开启了 `title` 且生成了标题时出现。

        - `type`: `string`

  - **`usage`** (必填)

    - 引用: [AnthropicMessageUsage](#schema-anthropic-message-usage) (`#/components/schemas/AnthropicMessageUsage`)

### schema-anthropic-message-stop-event

**AnthropicMessageStopEvent** — `#/components/schemas/AnthropicMessageStopEvent`

- title: `message_stop`

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["message_stop"]`

### schema-anthropic-ping-event

**AnthropicPingEvent** — `#/components/schemas/AnthropicPingEvent`

- title: `ping`

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["ping"]`

### schema-anthropic-user-message

**AnthropicUserMessage** — `#/components/schemas/AnthropicUserMessage`

- title: `用户消息`

- `type`: `object`

- `required`: `["role","content"]`

- **字段**

  - **`role`** (必填)

    - `type`: `string`

    - `enum`: `["user"]`

  - **`content`** (必填)

    - 引用: [AnthropicUserContent](#schema-anthropic-user-content) (`#/components/schemas/AnthropicUserContent`)

### schema-anthropic-assistant-message

**AnthropicAssistantMessage** — `#/components/schemas/AnthropicAssistantMessage`

- title: `助手消息`

历史 assistant 消息。回传时保留其内容块，包括思考、工具调用和网页搜索结果。

- `type`: `object`

- `required`: `["role","content"]`

- **字段**

  - **`role`** (必填)

    - `type`: `string`

    - `enum`: `["assistant"]`

  - **`content`** (必填)

    - 引用: [AnthropicAssistantContent](#schema-anthropic-assistant-content) (`#/components/schemas/AnthropicAssistantContent`)

### schema-anthropic-system-message

**AnthropicSystemMessage** — `#/components/schemas/AnthropicSystemMessage`

- title: `system 消息`

放在对话历史轮次之间的 system 消息。其内容可以包含 `tool_addition` 块，用来按需加载工具。system 消息不能出现在 assistant 的 `tool_use` 块和它对应的 `tool_result` 之间。详见[延迟加载工具](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md#deferred-tool-loading)。

- `type`: `object`

- `required`: `["role","content"]`

- **字段**

  - **`role`** (必填)

    - `type`: `string`

    - `enum`: `["system"]`

  - **`content`** (必填)

    消息内容，可以是字符串，或文本块与 `tool_addition` 块组成的列表。

    - **oneOf**

      - oneOf 1

        - 引用: [AnthropicTextContent](#schema-anthropic-text-content) (`#/components/schemas/AnthropicTextContent`)

      - oneOf 2

        - 引用: [AnthropicSystemMessageBlocks](#schema-anthropic-system-message-blocks) (`#/components/schemas/AnthropicSystemMessageBlocks`)

### schema-anthropic-latest-reminder-message

**AnthropicLatestReminderMessage** — `#/components/schemas/AnthropicLatestReminderMessage`

- title: `最新提醒消息`

DeepSeek 扩展。与 DeepSeek 网页端一样，向模型提供当前日期、地点、平台与语言。请紧挨着放在它所属的 `user` 消息之前，放在其他位置返回 `400`。无论是否使用联网工具均可使用。详见 [用户元信息标记指南](https://api-docs.deepseek.com/zh-cn/guides/latest_reminder.md)。

- `type`: `object`

- `required`: `["role","content"]`

- **字段**

  - **`role`** (必填)

    - `type`: `string`

    - `enum`: `["latest_reminder"]`

  - **`content`** (必填)

    `<date>,<weekday>,<location>,<platform>,<language>`，例如 `2026-11-11,星期三,新加坡,Web,中文`。

    - `type`: `string`

### schema-anthropic-text-content

**AnthropicTextContent** — `#/components/schemas/AnthropicTextContent`

- title: `文本内容`

- `type`: `string`

### schema-anthropic-system-blocks

**AnthropicSystemBlocks** — `#/components/schemas/AnthropicSystemBlocks`

- title: `系统文本块`

- `type`: `array`

- **数组元素**

  - 引用: [AnthropicTextBlock](#schema-anthropic-text-block) (`#/components/schemas/AnthropicTextBlock`)

### schema-anthropic-null-value

**AnthropicNullValue** — `#/components/schemas/AnthropicNullValue`

- title: `空值`

- `type`: `string`

- `nullable`: `true`

- `enum`: `[null]`

### schema-anthropic-client-tool

**AnthropicClientTool** — `#/components/schemas/AnthropicClientTool`

- title: `客户端工具`

应用收到 `tool_use` 块后执行该工具，并返回 `tool_result` 块。客户端工具应省略 `type` 字段；提供 `type` 会按服务端工具解析，`custom` 等不支持的值会返回 `422`。`cache_control` 会被忽略。

- `type`: `object`

- `required`: `["name","input_schema"]`

- **字段**

  - **`name`** (必填)

    唯一的工具名称，最多 128 个字符，仅可包含英文字母、数字、下划线或连字符。

    - `type`: `string`

    - `minLength`: `1`

    - `maxLength`: `128`

    - `pattern`: `^[a-zA-Z0-9_-]+$`

  - **`description`** (可选)

    说明工具的用途及使用时机。

    - `type`: `string`

    - `nullable`: `true`

  - **`input_schema`** (必填)

    描述工具参数的有效 JSON Schema，顶层 `type` 必须为 `object`。

    - `type`: `object`

    - **additionalProperties**

      - 数据结构: `true`

    **示例**

    ```json
    {
      "type": "object",
      "properties": {
        "city": {
          "type": "string"
        }
      },
      "required": [
        "city"
      ]
    }
    ```

  - **`defer_loading`** (可选)

    设为 `true` 时，工具会被声明，但在被 `tool_reference` 块（位于 `tool_result` 中）或 `tool_addition` 块（位于对话中途的 `system` 消息中）加载之前，不会展示给模型。`deepseek-flash` 支持，`deepseek-v4-pro` 忽略。请求中至少要有一个工具不带 `defer_loading`。详见[延迟加载工具](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md#deferred-tool-loading)。

    - `type`: `boolean`

    - `nullable`: `true`

- **not**

  - `required`: `["type"]`

### schema-anthropic-web-search-tool

**AnthropicWebSearchTool** — `#/components/schemas/AnthropicWebSearchTool`

- title: `网页搜索服务端工具`

服务端执行网页搜索，并在 assistant 消息中返回 `server_tool_use` 和 `web_search_tool_result` 块。两个 type 值选择的是同一工具。

- `type`: `object`

- `required`: `["type","name"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["web_search_20250305","web_search_20260209"]`

  - **`name`** (必填)

    - `type`: `string`

    - `enum`: `["web_search"]`

  - **`max_uses`** (可选)

    本次请求允许的最大搜索次数。默认值和服务端上限通常均为 5；Claude Code 搜索子 Agent 兼容请求的默认值和上限均为 1。超过相应上限的值会被截到上限。超过次数限制的搜索返回 `max_uses_exceeded` 结果。

    - `type`: `integer`

    - `minimum`: `0`

    - `nullable`: `true`

### schema-anthropic-deep-seek-web-search-tool

**AnthropicDeepSeekWebSearchTool** — `#/components/schemas/AnthropicDeepSeekWebSearchTool`

- title: `DeepSeek 联网搜索服务端工具`

DeepSeek 扩展。让模型联网搜索；开启思考时进行深度思考搜索。详见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md)。

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["deepseek_web_search"]`

  - **`name`** (可选)

    可选，服务端不校验。

    - `type`: `string`

    - `enum`: `["deepseek_web_search"]`

### schema-anthropic-deep-seek-read-url-tool

**AnthropicDeepSeekReadUrlTool** — `#/components/schemas/AnthropicDeepSeekReadUrlTool`

- title: `DeepSeek 阅读链接服务端工具`

DeepSeek 扩展。让模型阅读最后一条用户消息中的链接。详见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#read-links)。

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["deepseek_read_url"]`

  - **`name`** (可选)

    可选，服务端不校验。

    - `type`: `string`

    - `enum`: `["deepseek_read_url"]`

### schema-anthropic-tool-choice-auto

**AnthropicToolChoiceAuto** — `#/components/schemas/AnthropicToolChoiceAuto`

- title: `自动选择工具`

由模型决定是否调用工具，这是默认行为。

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["auto"]`

  - **`disable_parallel_tool_use`** (可选)

    兼容字段，会被忽略，不会禁用并行工具调用。

    - `type`: `boolean`

    - `nullable`: `true`

### schema-anthropic-tool-choice-any

**AnthropicToolChoiceAny** — `#/components/schemas/AnthropicToolChoiceAny`

- title: `任意工具（按自动选择处理）`

按 `auto` 处理，由模型决定是否调用工具。

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["any"]`

  - **`disable_parallel_tool_use`** (可选)

    兼容字段，会被忽略，不会禁用并行工具调用。

    - `type`: `boolean`

    - `nullable`: `true`

### schema-anthropic-tool-choice-named

**AnthropicToolChoiceNamed** — `#/components/schemas/AnthropicToolChoiceNamed`

- title: `指定工具`

选择指定工具。对于客户端工具，非思考模式下会强制调用，思考模式下则返回 `400` 错误。强制调用客户端工具时，请将 `thinking.type` 设为 `disabled`。

- `type`: `object`

- `required`: `["type","name"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["tool"]`

  - **`name`** (必填)

    `tools` 中已提供的工具名称。

    - `type`: `string`

  - **`disable_parallel_tool_use`** (可选)

    兼容字段，会被忽略，不会禁用并行工具调用。

    - `type`: `boolean`

    - `nullable`: `true`

### schema-anthropic-tool-choice-none

**AnthropicToolChoiceNone** — `#/components/schemas/AnthropicToolChoiceNone`

- title: `禁用工具调用`

禁用工具调用，即使请求中已提供 `tools`。

- `type`: `object`

- `required`: `["type"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["none"]`

### schema-anthropic-text-block

**AnthropicTextBlock** — `#/components/schemas/AnthropicTextBlock`

- title: `文本块`

每个文本块的 `type` 必须为 `"text"`，内容放在 `text` 字段中。请求中额外传入的 `cache_control` 和 `citations` 字段会被忽略。

- `type`: `object`

- `required`: `["type","text"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["text"]`

  - **`text`** (必填)

    文本内容。

    - `type`: `string`

  - **`citations`** (可选)

    该段文本引用的来源。回答引用了联网工具的结果时返回；请求中传入时会被忽略。

    - `type`: `array`

    - `nullable`: `true`

    - **数组元素**

      - 引用: [AnthropicWebSearchResultLocation](#schema-anthropic-web-search-result-location) (`#/components/schemas/AnthropicWebSearchResultLocation`)

### schema-anthropic-output-thinking-block

**AnthropicOutputThinkingBlock** — `#/components/schemas/AnthropicOutputThinkingBlock`

- title: `思考输出`

- `type`: `object`

- `required`: `["type","thinking","signature"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["thinking"]`

  - **`thinking`** (必填)

    生成的思考内容。在思考模式下继续工具调用对话时，请原样回传此内容块。

    - `type`: `string`

  - **`signature`** (必填)

    随思考内容块返回的不透明签名；回传内容块时请保留。

    - `type`: `string`

### schema-anthropic-tool-use-block

**AnthropicToolUseBlock** — `#/components/schemas/AnthropicToolUseBlock`

- title: `工具调用块`

出现在 assistant 消息中。每个工具调用块都必须在紧接的 user 消息中有对应的工具结果块。

- `type`: `object`

- `required`: `["type","id","name","input"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["tool_use"]`

  - **`id`** (必填)

    工具调用 ID，回传结果时作为 `tool_result.tool_use_id`。

    - `type`: `string`

  - **`name`** (必填)

    客户端工具名称。

    - `type`: `string`

  - **`input`** (必填)

    传给工具的 JSON 参数，通常为符合其 `input_schema` 的对象。

### schema-anthropic-output-server-tool-use-block

**AnthropicOutputServerToolUseBlock** — `#/components/schemas/AnthropicOutputServerToolUseBlock`

- title: `服务端工具调用输出`

描述由服务端执行的一次工具调用。请求级搜索计数另见 `usage.server_tool_use`，客户端无需执行此调用。

- `type`: `object`

- `required`: `["type","id","name","input","caller"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["server_tool_use"]`

  - **`id`** (必填)

    服务端工具调用的标识符。

    - `type`: `string`

  - **`name`** (必填)

    服务端工具名称：网页搜索为 `web_search`。使用联网工具时，为开启这项能力的工具名：搜索与深度思考搜索的步骤为 `deepseek_web_search`，阅读链接为 `deepseek_read_url`。

    - `type`: `string`

  - **`input`** (必填)

    传递给服务端工具的参数，为 JSON 值，通常是对象。使用联网工具时，`input.action` 为 `search`、`open_page`、`find_in_page` 或 `read_link`。

  - **`caller`** (必填)

    - title: `调用方`

    - `type`: `object`

    - `required`: `["type"]`

    - **字段**

      - **`type`** (必填)

        - `type`: `string`

        - `enum`: `["direct"]`

  - **`kind`** (可选)

    - 引用: [AnthropicDeepSeekWebToolsKind](#schema-anthropic-deep-seek-web-tools-kind) (`#/components/schemas/AnthropicDeepSeekWebToolsKind`)

### schema-anthropic-web-search-tool-result-block

**AnthropicWebSearchToolResultBlock** — `#/components/schemas/AnthropicWebSearchToolResultBlock`

- title: `网页搜索结果块`

- `type`: `object`

- `required`: `["type","tool_use_id","content"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["web_search_tool_result"]`

  - **`tool_use_id`** (必填)

    关联的 `server_tool_use` 块 ID。

    - `type`: `string`

  - **`content`** (必填)

    搜索结果或搜索错误项。随 assistant 消息回传时，应原样保留整个数组。

    - `type`: `array`

    - **数组元素**

      - 引用: [AnthropicWebSearchResultContent](#schema-anthropic-web-search-result-content) (`#/components/schemas/AnthropicWebSearchResultContent`)

  - **`kind`** (可选)

    - 引用: [AnthropicDeepSeekWebToolsKind](#schema-anthropic-deep-seek-web-tools-kind) (`#/components/schemas/AnthropicDeepSeekWebToolsKind`)

### schema-anthropic-web-fetch-tool-result-block

**AnthropicWebFetchToolResultBlock** — `#/components/schemas/AnthropicWebFetchToolResultBlock`

- title: `网页抓取结果块`

深度思考搜索中打开网页（`deepseek_web_search`）或 `deepseek_read_url` 阅读链接时返回。回传时请原样保留，包括 `kind` 和 `signature`。详见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#response-blocks)。

- `type`: `object`

- `required`: `["type","tool_use_id","content"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["web_fetch_tool_result"]`

  - **`tool_use_id`** (必填)

    关联的 `server_tool_use` 块 ID。

    - `type`: `string`

  - **`content`** (必填)

    抓取到的网页，或抓取失败的原因。

    - **oneOf**

      - oneOf 1

        - 引用: [AnthropicWebFetchResult](#schema-anthropic-web-fetch-result) (`#/components/schemas/AnthropicWebFetchResult`)

      - oneOf 2

        - 引用: [AnthropicWebFetchToolResultError](#schema-anthropic-web-fetch-tool-result-error) (`#/components/schemas/AnthropicWebFetchToolResultError`)

  - **`kind`** (可选)

    - 引用: [AnthropicDeepSeekWebToolsKind](#schema-anthropic-deep-seek-web-tools-kind) (`#/components/schemas/AnthropicDeepSeekWebToolsKind`)

  - **`signature`** (可选)

    DeepSeek 扩展字段。仅出现在成功的 `read_link` 结果上，内容是加密后的网页。回传时请原样保留，服务端据此把网页拼回上下文。

    - `type`: `string`

### schema-anthropic-content-block-delta

**AnthropicContentBlockDelta** — `#/components/schemas/AnthropicContentBlockDelta`

- title: `内容增量`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicTextDelta](#schema-anthropic-text-delta) (`#/components/schemas/AnthropicTextDelta`)

  - oneOf 2

    - 引用: [AnthropicThinkingDelta](#schema-anthropic-thinking-delta) (`#/components/schemas/AnthropicThinkingDelta`)

  - oneOf 3

    - 引用: [AnthropicSignatureDelta](#schema-anthropic-signature-delta) (`#/components/schemas/AnthropicSignatureDelta`)

  - oneOf 4

    - 引用: [AnthropicInputJsonDelta](#schema-anthropic-input-json-delta) (`#/components/schemas/AnthropicInputJsonDelta`)

  - oneOf 5

    - 引用: [AnthropicCitationsDelta](#schema-anthropic-citations-delta) (`#/components/schemas/AnthropicCitationsDelta`)

### schema-anthropic-user-content

**AnthropicUserContent** — `#/components/schemas/AnthropicUserContent`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicTextContent](#schema-anthropic-text-content) (`#/components/schemas/AnthropicTextContent`)

  - oneOf 2

    - 引用: [AnthropicUserBlocks](#schema-anthropic-user-blocks) (`#/components/schemas/AnthropicUserBlocks`)

### schema-anthropic-assistant-content

**AnthropicAssistantContent** — `#/components/schemas/AnthropicAssistantContent`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicTextContent](#schema-anthropic-text-content) (`#/components/schemas/AnthropicTextContent`)

  - oneOf 2

    - 引用: [AnthropicAssistantBlocks](#schema-anthropic-assistant-blocks) (`#/components/schemas/AnthropicAssistantBlocks`)

### schema-anthropic-system-message-blocks

**AnthropicSystemMessageBlocks** — `#/components/schemas/AnthropicSystemMessageBlocks`

- title: `system 消息内容块`

- `type`: `array`

- `minItems`: `1`

- **数组元素**

  - **oneOf**

    - oneOf 1

      - 引用: [AnthropicTextBlock](#schema-anthropic-text-block) (`#/components/schemas/AnthropicTextBlock`)

    - oneOf 2

      - 引用: [AnthropicToolAdditionBlock](#schema-anthropic-tool-addition-block) (`#/components/schemas/AnthropicToolAdditionBlock`)

### schema-anthropic-web-search-result-location

**AnthropicWebSearchResultLocation** — `#/components/schemas/AnthropicWebSearchResultLocation`

- title: `网页搜索引用`

回答引用的一个来源，随联网工具返回。

- `type`: `object`

- `required`: `["type","url"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["web_search_result_location"]`

  - **`url`** (必填)

    被引用来源的 URL。

    - `type`: `string`

  - **`title`** (可选)

    被引用来源的标题，未知时为 `null`。

    - `type`: `string`

    - `nullable`: `true`

  - **`encrypted_index`** (可选)

    恒为空字符串。

    - `type`: `string`

  - **`cited_text`** (可选)

    当前文本块截至该引用处的回答文本。与 Anthropic API 不同，它不是从来源中摘录的原文。

    - `type`: `string`

### schema-anthropic-deep-seek-web-tools-kind

**AnthropicDeepSeekWebToolsKind** — `#/components/schemas/AnthropicDeepSeekWebToolsKind`

- title: `联网工具能力`

DeepSeek 扩展字段，出现在联网工具产生的块上：`search` 表示联网搜索，`deep_search` 表示深度思考搜索，`read_link` 表示阅读用户消息中的链接，`image_search` 与 `deep_image_search`（深度思考搜索中）表示图片搜索。回传时请原样保留。

- `type`: `string`

- `enum`: `["search","deep_search","read_link","image_search","deep_image_search"]`

### schema-anthropic-web-search-result-content

**AnthropicWebSearchResultContent** — `#/components/schemas/AnthropicWebSearchResultContent`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicWebSearchResult](#schema-anthropic-web-search-result) (`#/components/schemas/AnthropicWebSearchResult`)

  - oneOf 2

    - 引用: [AnthropicWebSearchToolResultError](#schema-anthropic-web-search-tool-result-error) (`#/components/schemas/AnthropicWebSearchToolResultError`)

### schema-anthropic-web-fetch-result

**AnthropicWebFetchResult** — `#/components/schemas/AnthropicWebFetchResult`

- title: `网页抓取结果`

- `type`: `object`

- `required`: `["type","url","content"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["web_fetch_result"]`

  - **`url`** (必填)

    网页的 URL。

    - `type`: `string`

  - **`content`** (必填)

    - title: `网页文档`

    以文本文档形式表示的网页。

    - `type`: `object`

    - **字段**

      - **`type`** (可选)

        - `type`: `string`

        - `enum`: `["document"]`

      - **`source`** (可选)

        - title: `网页文本`

        - `type`: `object`

        - **字段**

          - **`type`** (可选)

            - `type`: `string`

            - `enum`: `["text"]`

          - **`media_type`** (可选)

            - `type`: `string`

            - `enum`: `["text/plain"]`

          - **`data`** (可选)

            恒为空字符串，不返回网页正文。`read_link` 的网页放在 `signature` 中。

            - `type`: `string`

      - **`title`** (可选)

        网页标题。

        - `type`: `string`

        - `nullable`: `true`

  - **`published_at`** (可选)

    DeepSeek 扩展字段，替代 `retrieved_at`。网页的发布时间，未知时为 `null`。阅读用户消息中的链接时，为网页上提取到的日期，格式不固定；深度思考搜索中打开的网页为 RFC 3339 时间戳。

    - `type`: `string`

    - `nullable`: `true`

### schema-anthropic-web-fetch-tool-result-error

**AnthropicWebFetchToolResultError** — `#/components/schemas/AnthropicWebFetchToolResultError`

- title: `网页抓取错误`

- `type`: `object`

- `required`: `["type","error_code"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["web_fetch_tool_result_error"]`

  - **`error_code`** (必填)

    抓取失败的原因。详见 [联网工具指南](https://api-docs.deepseek.com/zh-cn/guides/web_tools.md#response-blocks)。

    - `type`: `string`

    - `enum`: `["url_not_accessible","url_not_allowed","unavailable"]`

### schema-anthropic-text-delta

**AnthropicTextDelta** — `#/components/schemas/AnthropicTextDelta`

- title: `文本增量`

- `type`: `object`

- `required`: `["type","text"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["text_delta"]`

  - **`text`** (必填)

    将此文本追加到当前文本内容块。

    - `type`: `string`

### schema-anthropic-thinking-delta

**AnthropicThinkingDelta** — `#/components/schemas/AnthropicThinkingDelta`

- title: `思考增量`

- `type`: `object`

- `required`: `["type","thinking"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["thinking_delta"]`

  - **`thinking`** (必填)

    将此文本追加到当前思考内容块。

    - `type`: `string`

### schema-anthropic-signature-delta

**AnthropicSignatureDelta** — `#/components/schemas/AnthropicSignatureDelta`

- title: `签名增量`

- `type`: `object`

- `required`: `["type","signature"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["signature_delta"]`

  - **`signature`** (必填)

    已完成的思考内容块的签名。

    - `type`: `string`

### schema-anthropic-input-json-delta

**AnthropicInputJsonDelta** — `#/components/schemas/AnthropicInputJsonDelta`

- title: `工具输入增量`

- `type`: `object`

- `required`: `["type","partial_json"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["input_json_delta"]`

  - **`partial_json`** (必填)

    工具输入 JSON 的一个片段。拼接此内容块的全部片段，在 content\_block\_stop 后解析完整 JSON。

    - `type`: `string`

### schema-anthropic-citations-delta

**AnthropicCitationsDelta** — `#/components/schemas/AnthropicCitationsDelta`

- title: `引用增量`

向当前文本块追加一条引用，随联网工具返回。

- `type`: `object`

- `required`: `["type","citation"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["citations_delta"]`

  - **`citation`** (必填)

    - 引用: [AnthropicWebSearchResultLocation](#schema-anthropic-web-search-result-location) (`#/components/schemas/AnthropicWebSearchResultLocation`)

### schema-anthropic-user-blocks

**AnthropicUserBlocks** — `#/components/schemas/AnthropicUserBlocks`

- title: `用户内容块`

回复工具调用时，将所有 `tool_result` 块放在文本块或图片块之前。

- `type`: `array`

- `minItems`: `1`

- **数组元素**

  - 引用: [AnthropicUserContentBlock](#schema-anthropic-user-content-block) (`#/components/schemas/AnthropicUserContentBlock`)

### schema-anthropic-assistant-blocks

**AnthropicAssistantBlocks** — `#/components/schemas/AnthropicAssistantBlocks`

- title: `助手内容块`

- `type`: `array`

- `minItems`: `1`

- **数组元素**

  - 引用: [AnthropicAssistantContentBlock](#schema-anthropic-assistant-content-block) (`#/components/schemas/AnthropicAssistantContentBlock`)

### schema-anthropic-tool-addition-block

**AnthropicToolAdditionBlock** — `#/components/schemas/AnthropicToolAdditionBlock`

- title: `工具增加块`

加载请求顶层 `tools` 中声明的延迟加载工具。仅用于对话中途的 `system` 消息。只支持增加工具：不支持 `tool_removal` 和内联 `tool_definition` 块。

- `type`: `object`

- `required`: `["type","tool"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["tool_addition"]`

  - **`tool`** (必填)

    - `type`: `object`

    - `required`: `["type","name"]`

    - **字段**

      - **`type`** (必填)

        - `type`: `string`

        - `enum`: `["tool_reference"]`

      - **`name`** (必填)

        请求顶层 `tools` 中声明的工具名称。

        - `type`: `string`

### schema-anthropic-web-search-result

**AnthropicWebSearchResult** — `#/components/schemas/AnthropicWebSearchResult`

- title: `网页搜索结果`

- `type`: `object`

- `required`: `["type","title","url","encrypted_content"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["web_search_result"]`

  - **`title`** (必填)

    结果页面的标题。

    - `type`: `string`

  - **`url`** (必填)

    结果页面的 URL。

    - `type`: `string`

    - `format`: `uri`

  - **`encrypted_content`** (必填)

    不可直接读取的结果内容。回传结果时应原样保留该值。

    - `type`: `string`

  - **`page_age`** (可选)

    页面时效元数据（如有），可以为 `null`。

    - `type`: `string`

    - `nullable`: `true`

  - **`snippet`** (可选)

    DeepSeek 扩展字段。用于展示的结果摘要纯文本。

    - `type`: `string`

    - `nullable`: `true`

  - **`site_name`** (可选)

    DeepSeek 扩展字段。站点名称，未知时为 `null`。

    - `type`: `string`

    - `nullable`: `true`

  - **`site_icon`** (可选)

    DeepSeek 扩展字段。站点图标的 URL，未知时为 `null`。

    - `type`: `string`

    - `nullable`: `true`

### schema-anthropic-web-search-tool-result-error

**AnthropicWebSearchToolResultError** — `#/components/schemas/AnthropicWebSearchToolResultError`

- title: `网页搜索错误`

- `type`: `object`

- `required`: `["type","error_code"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["web_search_tool_result_error"]`

  - **`error_code`** (必填)

    服务端搜索失败的原因。

    - `type`: `string`

    - `enum`: `["invalid_tool_input","unavailable","max_uses_exceeded","too_many_requests","query_too_long","request_too_large"]`

### schema-anthropic-user-content-block

**AnthropicUserContentBlock** — `#/components/schemas/AnthropicUserContentBlock`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicTextBlock](#schema-anthropic-text-block) (`#/components/schemas/AnthropicTextBlock`)

  - oneOf 2

    - 引用: [AnthropicImageBlock](#schema-anthropic-image-block) (`#/components/schemas/AnthropicImageBlock`)

  - oneOf 3

    - 引用: [AnthropicDocumentBlock](#schema-anthropic-document-block) (`#/components/schemas/AnthropicDocumentBlock`)

  - oneOf 4

    - 引用: [AnthropicToolResultBlock](#schema-anthropic-tool-result-block) (`#/components/schemas/AnthropicToolResultBlock`)

### schema-anthropic-assistant-content-block

**AnthropicAssistantContentBlock** — `#/components/schemas/AnthropicAssistantContentBlock`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicTextBlock](#schema-anthropic-text-block) (`#/components/schemas/AnthropicTextBlock`)

  - oneOf 2

    - 引用: [AnthropicThinkingBlock](#schema-anthropic-thinking-block) (`#/components/schemas/AnthropicThinkingBlock`)

  - oneOf 3

    - 引用: [AnthropicToolUseBlock](#schema-anthropic-tool-use-block) (`#/components/schemas/AnthropicToolUseBlock`)

  - oneOf 4

    - 引用: [AnthropicServerToolUseBlock](#schema-anthropic-server-tool-use-block) (`#/components/schemas/AnthropicServerToolUseBlock`)

  - oneOf 5

    - 引用: [AnthropicWebSearchToolResultBlock](#schema-anthropic-web-search-tool-result-block) (`#/components/schemas/AnthropicWebSearchToolResultBlock`)

  - oneOf 6

    - 引用: [AnthropicWebFetchToolResultBlock](#schema-anthropic-web-fetch-tool-result-block) (`#/components/schemas/AnthropicWebFetchToolResultBlock`)

### schema-anthropic-image-block

**AnthropicImageBlock** — `#/components/schemas/AnthropicImageBlock`

- title: `图片块`

`deepseek-flash` 支持用户消息和工具结果中的图片输入，不支持 assistant 消息中的图片。`deepseek-v4-pro` 不支持图片输入。图片限制见[视觉理解指南](https://api-docs.deepseek.com/zh-cn/guides/vision.md)。

- `type`: `object`

- `required`: `["type","source"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["image"]`

  - **`source`** (必填)

    - 引用: [AnthropicImageSource](#schema-anthropic-image-source) (`#/components/schemas/AnthropicImageSource`)

### schema-anthropic-document-block

**AnthropicDocumentBlock** — `#/components/schemas/AnthropicDocumentBlock`

- title: `文档块`

供模型阅读的文档，支持出现在用户消息中。详见 [文件解析指南](https://api-docs.deepseek.com/zh-cn/guides/document_parsing.md#document-qa)。

- `type`: `object`

- `required`: `["type","source"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["document"]`

  - **`source`** (必填)

    - **oneOf**

      - oneOf 1

        - 引用: [AnthropicFileDocumentSource](#schema-anthropic-file-document-source) (`#/components/schemas/AnthropicFileDocumentSource`)

      - oneOf 2

        - 引用: [AnthropicTextDocumentSource](#schema-anthropic-text-document-source) (`#/components/schemas/AnthropicTextDocumentSource`)

  - **`title`** (可选)

    可选。`text` 来源的文档展示给模型的文件名。

    - `type`: `string`

### schema-anthropic-tool-result-block

**AnthropicToolResultBlock** — `#/components/schemas/AnthropicToolResultBlock`

- title: `工具结果块`

仅用于 user 消息。为每个待处理的工具调用 ID 返回一个结果，不得重复，并将结果放在所有文本块或图片块之前。`content` 中还可以包含 `tool_reference` 块，用来按需加载工具。

- `type`: `object`

- `required`: `["type","tool_use_id"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["tool_result"]`

  - **`tool_use_id`** (必填)

    紧接在前的 assistant 消息中对应 `tool_use` 块的 ID。

    - `type`: `string`

  - **`content`** (可选)

    - 引用: [AnthropicToolResultContent](#schema-anthropic-tool-result-content) (`#/components/schemas/AnthropicToolResultContent`)

  - **`is_error`** (可选)

    兼容字段，会被忽略。请在 `content` 中提供错误详情。

    - `type`: `boolean`

    - `nullable`: `true`

### schema-anthropic-thinking-block

**AnthropicThinkingBlock** — `#/components/schemas/AnthropicThinkingBlock`

- title: `思考块`

- `type`: `object`

- `required`: `["type","thinking"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["thinking"]`

  - **`thinking`** (必填)

    模型返回的思考内容。思考模式下继续工具调用轮次时，应原样回传。

    - `type`: `string`

  - **`signature`** (可选)

    思考块附带的签名。回传该块时应保留；输入签名目前不会被校验。

    - `type`: `string`

    - `nullable`: `true`

### schema-anthropic-server-tool-use-block

**AnthropicServerToolUseBlock** — `#/components/schemas/AnthropicServerToolUseBlock`

- title: `服务端工具调用块`

服务端执行网页搜索、`deepseek_web_search` 或 `deepseek_read_url` 时返回。对应的 `web_search_tool_result` 或 `web_fetch_tool_result` 出现在同一条 assistant 消息中，客户端无需执行该工具。

- `type`: `object`

- `required`: `["type","id","name","input"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["server_tool_use"]`

  - **`id`** (必填)

    服务端工具调用 ID。

    - `type`: `string`

  - **`name`** (必填)

    - `type`: `string`

    - `enum`: `["web_search","web_fetch","deepseek_web_search","deepseek_read_url"]`

  - **`input`** (必填)

    服务端工具参数，为 JSON 值，通常是 `{"query":"..."}` 这样的对象。回传 assistant 消息时应保留。

  - **`caller`** (可选)

    标识直接调用的服务端工具。

    - `type`: `object`

    - `required`: `["type"]`

    - **字段**

      - **`type`** (必填)

        - `type`: `string`

        - `enum`: `["direct"]`

  - **`kind`** (可选)

    - 引用: [AnthropicDeepSeekWebToolsKind](#schema-anthropic-deep-seek-web-tools-kind) (`#/components/schemas/AnthropicDeepSeekWebToolsKind`)

### schema-anthropic-image-source

**AnthropicImageSource** — `#/components/schemas/AnthropicImageSource`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicBase64ImageSource](#schema-anthropic-base-64-image-source) (`#/components/schemas/AnthropicBase64ImageSource`)

  - oneOf 2

    - 引用: [AnthropicUrlImageSource](#schema-anthropic-url-image-source) (`#/components/schemas/AnthropicUrlImageSource`)

  - oneOf 3

    - 引用: [AnthropicFileImageSource](#schema-anthropic-file-image-source) (`#/components/schemas/AnthropicFileImageSource`)

### schema-anthropic-file-document-source

**AnthropicFileDocumentSource** — `#/components/schemas/AnthropicFileDocumentSource`

- title: `已上传的文件`

请求必须携带 `anthropic-beta: files-api-2025-04-14` 请求头。

- `type`: `object`

- `required`: `["type","file_id"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["file"]`

  - **`file_id`** (必填)

    通过 [Files API](https://api-docs.deepseek.com/zh-cn/guides/files_api.md) 上传的文件 ID，形如 `file-api-...`。

    - `type`: `string`

### schema-anthropic-text-document-source

**AnthropicTextDocumentSource** — `#/components/schemas/AnthropicTextDocumentSource`

- title: `内联文本`

- `type`: `object`

- `required`: `["type","data"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["text"]`

  - **`media_type`** (可选)

    - `type`: `string`

    - `enum`: `["text/plain"]`

  - **`data`** (必填)

    文档的文本内容。

    - `type`: `string`

### schema-anthropic-tool-result-content

**AnthropicToolResultContent** — `#/components/schemas/AnthropicToolResultContent`

工具输出，可以是字符串或文本、图片、`tool_reference` 块数组。省略或为 `null` 时结果为空。

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicTextContent](#schema-anthropic-text-content) (`#/components/schemas/AnthropicTextContent`)

  - oneOf 2

    - 引用: [AnthropicToolResultBlocks](#schema-anthropic-tool-result-blocks) (`#/components/schemas/AnthropicToolResultBlocks`)

  - oneOf 3

    - 引用: [AnthropicNullValue](#schema-anthropic-null-value) (`#/components/schemas/AnthropicNullValue`)

### schema-anthropic-base-64-image-source

**AnthropicBase64ImageSource** — `#/components/schemas/AnthropicBase64ImageSource`

- title: `Base64 图片`

- `type`: `object`

- `required`: `["type","media_type","data"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["base64"]`

  - **`media_type`** (必填)

    - `type`: `string`

    - `enum`: `["image/jpeg","image/png","image/gif","image/webp"]`

  - **`data`** (必填)

    Base64 编码的图片数据，不包含 data URL 前缀。

    - `type`: `string`

### schema-anthropic-url-image-source

**AnthropicUrlImageSource** — `#/components/schemas/AnthropicUrlImageSource`

- title: `图片 URL`

- `type`: `object`

- `required`: `["type","url"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["url"]`

  - **`url`** (必填)

    服务端可下载图片的 HTTP 或 HTTPS URL。

    - `type`: `string`

    - `format`: `uri`

### schema-anthropic-file-image-source

**AnthropicFileImageSource** — `#/components/schemas/AnthropicFileImageSource`

- title: `已上传的图片文件`

请求必须携带 `anthropic-beta: files-api-2025-04-14` 请求头。

- `type`: `object`

- `required`: `["type","file_id"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["file"]`

  - **`file_id`** (必填)

    已上传图片文件的 ID，见 [Files API 指南](https://api-docs.deepseek.com/zh-cn/guides/files_api.md#anthropic-compatible-files-api)。

    - `type`: `string`

### schema-anthropic-tool-result-blocks

**AnthropicToolResultBlocks** — `#/components/schemas/AnthropicToolResultBlocks`

- title: `工具结果内容块`

- `type`: `array`

- **数组元素**

  - 引用: [AnthropicToolResultContentBlock](#schema-anthropic-tool-result-content-block) (`#/components/schemas/AnthropicToolResultContentBlock`)

### schema-anthropic-tool-result-content-block

**AnthropicToolResultContentBlock** — `#/components/schemas/AnthropicToolResultContentBlock`

- **oneOf**

  - oneOf 1

    - 引用: [AnthropicTextBlock](#schema-anthropic-text-block) (`#/components/schemas/AnthropicTextBlock`)

  - oneOf 2

    - 引用: [AnthropicImageBlock](#schema-anthropic-image-block) (`#/components/schemas/AnthropicImageBlock`)

  - oneOf 3

    - 引用: [AnthropicToolReferenceBlock](#schema-anthropic-tool-reference-block) (`#/components/schemas/AnthropicToolReferenceBlock`)

### schema-anthropic-tool-reference-block

**AnthropicToolReferenceBlock** — `#/components/schemas/AnthropicToolReferenceBlock`

- title: `工具引用块`

加载请求顶层 `tools` 中声明的延迟加载工具。仅用于 `tool_result.content`。客户端工具搜索命中的每个工具都以一个 `tool_reference` 块返回。详见[延迟加载工具](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md#deferred-tool-loading)。

- `type`: `object`

- `required`: `["type","tool_name"]`

- **字段**

  - **`type`** (必填)

    - `type`: `string`

    - `enum`: `["tool_reference"]`

  - **`tool_name`** (必填)

    请求顶层 `tools` 中声明的工具名称。

    - `type`: `string`
# 获取模型列表

列出当前可用的模型，并提供各模型的元数据：展示名称、上下文窗口、输出上限、支持的输入/输出模态、支持的推理强度（effort）档位，以及按 API 协议声明的能力。请前往[模型 & 价格](https://api-docs.deepseek.com/zh-cn/quick_start/pricing.md)查看当前支持的模型列表

## 接口

```http
GET /models
```

operationId: `listModels`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 响应

### 200

OK, 返回模型列表

#### application/json

- 引用: [ListModelsResponse](#schema-list-models-response) (`#/components/schemas/ListModelsResponse`)

**示例**

```json
{
  "object": "list",
  "data": [
    {
      "id": "deepseek-flash",
      "object": "model",
      "owned_by": "deepseek",
      "name": "DeepSeek-V4.1-Flash",
      "context_window": 1048576,
      "max_output_tokens": 393216,
      "input_modalities": ["text", "image"],
      "output_modalities": ["text"],
      "effort": {
        "supported_levels": ["low", "high", "max"],
        "default_level": "high"
      },
      "api_capabilities": {
        "anthropic_messages": {
          "system_prompt_update": "in-history",
          "tool_update": "addition-only"
        }
      }
    },
    {
      "id": "deepseek-v4-pro",
      "object": "model",
      "owned_by": "deepseek",
      "name": "DeepSeek-V4-Pro",
      "context_window": 1048576,
      "max_output_tokens": 393216,
      "input_modalities": ["text"],
      "output_modalities": ["text"],
      "effort": {
        "supported_levels": ["low", "high", "max"],
        "default_level": "high"
      },
      "api_capabilities": {
        "anthropic_messages": {
          "system_prompt_update": "leading-only",
          "tool_update": "leading-only"
        }
      }
    }
  ]
}
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
curl --silent --show-error --max-time 60 "https://api.deepseek.com/models" \
  --header "Authorization: Bearer ${DEEPSEEK_API_KEY}"
```

### Python — OpenAI SDK

```python
# Set DEEPSEEK_API_KEY to your API key before running this example.
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
    timeout=60.0,
)

models = client.models.list()
print(models.model_dump_json(indent=2))
```

## 引用的数据结构

### schema-list-models-response

**ListModelsResponse** — `#/components/schemas/ListModelsResponse`

- `type`: `object`

- `required`: `["object","data"]`

- **字段**

  - **`object`** (必填)

    对象的类型，其值为 `list`。

    - `type`: `string`

    - `enum`: `["list"]`

  - **`data`** (必填)

    模型对象列表。

    - `type`: `array`

    - **数组元素**

      - 引用: [Model](#schema-model) (`#/components/schemas/Model`)

### schema-model

**Model** — `#/components/schemas/Model`

- title: `Model`

描述一个可通过 API 使用的 DeepSeek 模型。除标识字段外，每个模型还带有机器可读的能力与限制元数据；当某项信息对该模型不可用时，对应的元数据字段可能缺省。

- `type`: `object`

- `required`: `["id","object","owned_by"]`

- **字段**

  - **`id`** (必填)

    模型的标识符，用于在 API 接口中引用该模型。

    - `type`: `string`

  - **`object`** (必填)

    对象的类型，其值为 `model`。

    - `type`: `string`

    - `enum`: `["model"]`

  - **`owned_by`** (必填)

    拥有该模型的组织。

    - `type`: `string`

  - **`name`** (可选)

    模型的展示名称，供模型选择器和模型发现工具使用。

    - `type`: `string`

  - **`context_window`** (可选)

    上下文窗口的 token 总容量，输入与输出 token 合计。

    - `type`: `integer`

  - **`max_output_tokens`** (可选)

    服务端允许单次响应输出的 token 数的上限，即 `max_tokens` 可接受的最大值。

    - `type`: `integer`

  - **`input_modalities`** (可选)

    模型接受的输入类型。

    - `type`: `array`

    - **数组元素**

      - `type`: `string`

      - `enum`: `["text","image"]`

  - **`output_modalities`** (可选)

    模型可生成的媒体类型。

    - `type`: `array`

    - **数组元素**

      - `type`: `string`

      - `enum`: `["text"]`

  - **`effort`** (可选)

    开启思考模式时可用的推理强度（effort）档位。

    - `type`: `object`

    - `required`: `["supported_levels"]`

    - **字段**

      - **`supported_levels`** (必填)

        开启思考模式时模型支持的推理强度档位，按建议的展示顺序排列。这些值即 `reasoning_effort` 参数可接受的取值；用于关闭思考模式的 `none` 不包含在内。

        - `type`: `array`

        - **数组元素**

          - `type`: `string`

      - **`default_level`** (可选)

        开启思考模式且请求未指定推理强度时，服务端使用的默认档位。一定属于 `supported_levels`。仅在服务端为该模型定义了默认档位时返回。

        - `type`: `string`

  - **`api_capabilities`** (可选)

    按 API 协议声明的模型行为。

    - `type`: `object`

    - **字段**

      - **`anthropic_messages`** (可选)

        通过 [Anthropic Messages API](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md) 使用该模型时适用的能力。

        - `type`: `object`

        - `required`: `["system_prompt_update","tool_update"]`

        - **字段**

          - **`system_prompt_update`** (必填)

            对话过程中更新 system 提示词时，模型采用新提示词的方式。

            - `leading-only`：只有对话开头的 system 提示词生效。要更改提示词，需修改开头这条 system 提示词；历史中后续出现的 system 消息不会被视为提示词更新。

            - `in-history`：可以在对话历史中追加 `system` 消息。最新的一条 `system` 消息会更新当前生效的 system 提示词；冲突时以更晚的为准（此前的 `system` 消息仍保留在历史中，不冲突的指令仍可能生效）。

            - `type`: `string`

            - `enum`: `["leading-only","in-history"]`

          - **`tool_update`** (必填)

            对话过程中增删工具时，模型采用新工具列表的方式。

            - `leading-only`：只使用请求顶层声明的工具，`defer_loading`、`tool_addition` 和 `tool_reference` 的加载效果会被忽略（`tool_reference` 会按工具名纯文本处理）。工具变化时，每次请求都要重新发送完整的 `tools` 数组。

            - `addition-only`：以 `defer_loading: true` 声明的工具，会在后续 `system` 消息包含 `tool_addition` 块，或 `tool_result` 包含 `tool_reference` 块时被加载。不支持 `tool_removal` 块。

            - `type`: `string`

            - `enum`: `["leading-only","addition-only"]`
# 查询余额

查询账号余额

## 接口

```http
GET /user/balance
```

operationId: `getUserBalance`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 响应

### 200

OK, 返回用户余额详情

#### application/json

- 引用: [GetUserBalanceResponse](#schema-get-user-balance-response) (`#/components/schemas/GetUserBalanceResponse`)

**示例**

```json
{
  "is_available": true,
  "balance_infos": [
    {
      "currency": "CNY",
      "total_balance": "110.00",
      "granted_balance": "10.00",
      "topped_up_balance": "100.00"
    }
  ]
}
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
curl --silent --show-error --max-time 60 "https://api.deepseek.com/user/balance" \
  --header "Authorization: Bearer ${DEEPSEEK_API_KEY}"
```

### Python — requests

```python
# Set DEEPSEEK_API_KEY to your API key before running this example.
import os
import requests

response = requests.get(
    "https://api.deepseek.com/user/balance",
    headers={"Authorization": f"Bearer {os.environ['DEEPSEEK_API_KEY']}"},
    timeout=60,
)
response.raise_for_status()
print(response.json())
```

## 引用的数据结构

### schema-get-user-balance-response

**GetUserBalanceResponse** — `#/components/schemas/GetUserBalanceResponse`

- `type`: `object`

- **字段**

  - **`is_available`** (可选)

    当前账户是否有余额可供 API 调用

    - `type`: `boolean`

  - **`balance_infos`** (可选)

    - `type`: `array`

    - **数组元素**

      - `type`: `object`

      - **字段**

        - **`currency`** (可选)

          货币，人民币或美元

          - `type`: `string`

          - `enum`: `["CNY","USD"]`

        - **`total_balance`** (可选)

          总的可用余额，包括赠金和充值余额

          - `type`: `string`

          - `nullable`: `false`

          **示例**

          ```json
          "110.00"
          ```

        - **`granted_balance`** (可选)

          未过期的赠金余额

          - `type`: `string`

          - `nullable`: `false`

          **示例**

          ```json
          "10.00"
          ```

        - **`topped_up_balance`** (可选)

          充值余额

          - `type`: `string`

          - `nullable`: `false`

          **示例**

          ```json
          "100.00"
          ```
# 上传文件

上传图片文件，之后可在对话补全请求中通过其 `file_id` 引用。

支持的格式：JPEG、PNG、GIF、WebP。格式由文件内容判断。详见 [Files API 指南](https://api-docs.deepseek.com/zh-cn/guides/files_api.md)。

上传文档时，把 `purpose` 设为 `text_recognition` 或 `rich_layout_recognition`，并放在 `file` 字段之前。详见 [文件解析指南](https://api-docs.deepseek.com/zh-cn/guides/document_parsing.md)。

## 接口

```http
POST /files
```

operationId: `createFile`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 请求体

**必填**

### multipart/form-data

- 引用: [CreateFileRequest](#schema-create-file-request) (`#/components/schemas/CreateFileRequest`)

## 响应

### 200

OK, 返回上传的 `file object`。

#### application/json

- 引用: [FileObject](#schema-file-object) (`#/components/schemas/FileObject`)

**示例**

```json
{
  "id": "file-api-0a1b2c3d4e5f60718293a4b5c6d7e8f9",
  "object": "file",
  "bytes": 102400,
  "created_at": 1700000000,
  "filename": "image.jpg",
  "purpose": "user_data"
}
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
# Set DEEPSEEK_FILE_PATH to a local JPEG, PNG, GIF, or WebP image.
curl --silent --show-error --max-time 60 "https://api.deepseek.com/files" \
  --header "Authorization: Bearer ${DEEPSEEK_API_KEY}" \
  --form "purpose=user_data" \
  --form "file=@${DEEPSEEK_FILE_PATH}"
```

### Python — OpenAI SDK

```python
# Set DEEPSEEK_API_KEY to your API key before running this example.
# Set DEEPSEEK_FILE_PATH to a local JPEG, PNG, GIF, or WebP image.
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
    timeout=60.0,
)

with open(os.environ["DEEPSEEK_FILE_PATH"], "rb") as image:
    uploaded = client.files.create(file=image, purpose="user_data")
print(uploaded.model_dump_json(indent=2))
```

## 引用的数据结构

### schema-create-file-request

**CreateFileRequest** — `#/components/schemas/CreateFileRequest`

- `type`: `object`

- `required`: `["file","purpose"]`

- **字段**

  - **`purpose`** (必填)

    上传文件的用途。上传文档时，请把该字段放在 `file` 之前。各用途支持的文件类型见 [Files API 指南](https://api-docs.deepseek.com/zh-cn/guides/files_api.md)。

    - `type`: `string`

    - `enum`: `["user_data","text_recognition","rich_layout_recognition"]`

  - **`file`** (必填)

    要上传的文件。可上传的文件类型取决于 `purpose`。

    - `type`: `string`

    - `format`: `binary`

  - **`expires_after[anchor]`** (可选)

    过期时间的锚点。若提供，必须为 `created_at`，且需与 `expires_after[seconds]` 一起使用。

    - `type`: `string`

    - `enum`: `["created_at"]`

  - **`expires_after[seconds]`** (可选)

    文件的有效期（秒），取值在 3600（1 小时）到 2592000（30 天）之间。需与 `expires_after[anchor]` 一起使用。不传这两个 `expires_after` 字段则文件永久有效。

    - `type`: `integer`

    - `minimum`: `3600`

    - `maximum`: `2592000`

### schema-file-object

**FileObject** — `#/components/schemas/FileObject`

描述一个已上传到 Files API 的文件。以 OCR 用途上传的文件只在解析成功后返回。

- `type`: `object`

- `required`: `["id","object","bytes","created_at","filename","purpose"]`

- **字段**

  - **`id`** (必填)

    文件标识符，形如 `file-api-...`，可在对话补全请求中引用。

    - `type`: `string`

  - **`object`** (必填)

    对象的类型，其值为 `file`。

    - `type`: `string`

    - `enum`: `["file"]`

  - **`bytes`** (必填)

    文件大小（字节）。

    - `type`: `integer`

  - **`created_at`** (必填)

    文件创建时的 Unix 时间戳（以秒为单位）。

    - `type`: `integer`

  - **`filename`** (必填)

    文件名。

    - `type`: `string`

  - **`purpose`** (必填)

    文件的用途。

    - `type`: `string`

    - `enum`: `["user_data","text_recognition","rich_layout_recognition"]`

  - **`expires_at`** (可选)

    文件过期时的 Unix 时间戳（以秒为单位）。仅在上传时设置了过期时间才会出现。

    - `type`: `integer`
# 列出文件

返回属于该用户的文件列表，使用游标分页。

## 接口

```http
GET /files
```

operationId: `listFiles`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 请求参数

**`after`** (query) — 可选

用于分页的 `file_id` 游标，返回排在该文件之后的文件。

- `type`: `string`

**`limit`** (query) — 可选

要返回的文件数量，取值在 1 到 1000 之间。

- `type`: `integer`

- `minimum`: `1`

- `maximum`: `1000`

- `default`: `1000`

**`order`** (query) — 可选

按创建时间排序：`asc` 升序，`desc` 降序。

- `type`: `string`

- `enum`: `["asc","desc"]`

- `default`: `asc`

**`purpose`** (query) — 可选

只返回指定用途的文件。

- `type`: `string`

- `enum`: `["user_data","text_recognition","rich_layout_recognition"]`

## 响应

### 200

OK, 返回 `file object` 列表。

#### application/json

- 引用: [ListFilesResponse](#schema-list-files-response) (`#/components/schemas/ListFilesResponse`)

**示例**

```json
{
  "object": "list",
  "data": [
    {
      "id": "file-api-0a1b2c3d4e5f60718293a4b5c6d7e8f9",
      "object": "file",
      "bytes": 102400,
      "created_at": 1700000000,
      "filename": "image.jpg",
      "purpose": "user_data"
    }
  ],
  "first_id": "file-api-0a1b2c3d4e5f60718293a4b5c6d7e8f9",
  "last_id": "file-api-0a1b2c3d4e5f60718293a4b5c6d7e8f9",
  "has_more": false
}
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
curl --silent --show-error --max-time 60 "https://api.deepseek.com/files?limit=2" \
  --header "Authorization: Bearer ${DEEPSEEK_API_KEY}"
```

### Python — OpenAI SDK

```python
# Set DEEPSEEK_API_KEY to your API key before running this example.
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
    timeout=60.0,
)

files = client.files.list(limit=2)
print(files.model_dump_json(indent=2))
```

## 引用的数据结构

### schema-list-files-response

**ListFilesResponse** — `#/components/schemas/ListFilesResponse`

- `type`: `object`

- `required`: `["object","data","has_more"]`

- **字段**

  - **`object`** (必填)

    对象的类型，其值为 `list`。

    - `type`: `string`

    - `enum`: `["list"]`

  - **`data`** (必填)

    文件对象列表。

    - `type`: `array`

    - **数组元素**

      - 引用: [FileObject](#schema-file-object) (`#/components/schemas/FileObject`)

  - **`first_id`** (可选)

    列表中第一个文件的 ID，可用作分页游标。

    - `type`: `string`

  - **`last_id`** (可选)

    列表中最后一个文件的 ID，可用作分页游标。

    - `type`: `string`

  - **`has_more`** (必填)

    是否还有更多文件。

    - `type`: `boolean`

### schema-file-object

**FileObject** — `#/components/schemas/FileObject`

描述一个已上传到 Files API 的文件。以 OCR 用途上传的文件只在解析成功后返回。

- `type`: `object`

- `required`: `["id","object","bytes","created_at","filename","purpose"]`

- **字段**

  - **`id`** (必填)

    文件标识符，形如 `file-api-...`，可在对话补全请求中引用。

    - `type`: `string`

  - **`object`** (必填)

    对象的类型，其值为 `file`。

    - `type`: `string`

    - `enum`: `["file"]`

  - **`bytes`** (必填)

    文件大小（字节）。

    - `type`: `integer`

  - **`created_at`** (必填)

    文件创建时的 Unix 时间戳（以秒为单位）。

    - `type`: `integer`

  - **`filename`** (必填)

    文件名。

    - `type`: `string`

  - **`purpose`** (必填)

    文件的用途。

    - `type`: `string`

    - `enum`: `["user_data","text_recognition","rich_layout_recognition"]`

  - **`expires_at`** (可选)

    文件过期时的 Unix 时间戳（以秒为单位）。仅在上传时设置了过期时间才会出现。

    - `type`: `integer`
# 查询文件

返回指定文件的信息。

## 接口

```http
GET /files/{file_id}
```

operationId: `retrieveFile`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 请求参数

**`file_id`** (path) — 必填

要查询的文件 ID。

- `type`: `string`

## 响应

### 200

OK, 返回 `file object`。

#### application/json

- 引用: [FileObject](#schema-file-object) (`#/components/schemas/FileObject`)

**示例**

```json
{
  "id": "file-api-0a1b2c3d4e5f60718293a4b5c6d7e8f9",
  "object": "file",
  "bytes": 102400,
  "created_at": 1700000000,
  "filename": "image.jpg",
  "purpose": "user_data"
}
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
# Set DEEPSEEK_FILE_ID to the id returned by the upload example.
curl --silent --show-error --max-time 60 "https://api.deepseek.com/files/${DEEPSEEK_FILE_ID}" \
  --header "Authorization: Bearer ${DEEPSEEK_API_KEY}"
```

### Python — OpenAI SDK

```python
# Set DEEPSEEK_API_KEY to your API key before running this example.
# Set DEEPSEEK_FILE_ID to the id returned by the upload example.
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
    timeout=60.0,
)

info = client.files.retrieve(os.environ["DEEPSEEK_FILE_ID"])
print(info.model_dump_json(indent=2))
```

## 引用的数据结构

### schema-file-object

**FileObject** — `#/components/schemas/FileObject`

描述一个已上传到 Files API 的文件。以 OCR 用途上传的文件只在解析成功后返回。

- `type`: `object`

- `required`: `["id","object","bytes","created_at","filename","purpose"]`

- **字段**

  - **`id`** (必填)

    文件标识符，形如 `file-api-...`，可在对话补全请求中引用。

    - `type`: `string`

  - **`object`** (必填)

    对象的类型，其值为 `file`。

    - `type`: `string`

    - `enum`: `["file"]`

  - **`bytes`** (必填)

    文件大小（字节）。

    - `type`: `integer`

  - **`created_at`** (必填)

    文件创建时的 Unix 时间戳（以秒为单位）。

    - `type`: `integer`

  - **`filename`** (必填)

    文件名。

    - `type`: `string`

  - **`purpose`** (必填)

    文件的用途。

    - `type`: `string`

    - `enum`: `["user_data","text_recognition","rich_layout_recognition"]`

  - **`expires_at`** (可选)

    文件过期时的 Unix 时间戳（以秒为单位）。仅在上传时设置了过期时间才会出现。

    - `type`: `integer`
# 网页搜索

按 query 搜索网页，返回结构化的结果列表。支持的搜索语法、错误处理和计费说明请参考[网页搜索与抓取指南](https://api-docs.deepseek.com/zh-cn/guides/search.md)。

## 接口

```http
POST /v1/tools/search
```

operationId: `search`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 请求体

**必填**

### application/json

- 引用: [SearchRequest](#schema-search-request) (`#/components/schemas/SearchRequest`)

## 响应

### 200

OK, 返回搜索结果。

#### application/json

- 引用: [SearchResponse](#schema-search-response) (`#/components/schemas/SearchResponse`)

**示例**

```json
{
  "results": [
    {
      "rerank_score": 2.4,
      "title": "DeepSeek V4 model released",
      "url": "https://example.com/deepseek-v4",
      "snippet": "DeepSeek V4 is now available, with tool calling and long-context support.",
      "summary": "DeepSeek has released the V4 model. The release adds improved tool calling and long-context support for agent workflows.",
      "content": "",
      "site_name": "Example News",
      "site_icon": "https://example.com/favicon.ico",
      "date": "2026-06-01T00:00:00+00:00",
      "authority": 3
    }
  ]
}
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
curl --silent --show-error --max-time 60 "https://api.deepseek.com/v1/tools/search" \
  --header "Authorization: Bearer ${DEEPSEEK_API_KEY}" \
  --header "Content-Type: application/json" \
  --data '{
  "query": "DeepSeek API documentation",
  "count": 1,
  "need_content": false
}'
```

### Python — requests

```python
# Set DEEPSEEK_API_KEY to your API key before running this example.
import os
import requests

response = requests.post(
    "https://api.deepseek.com/v1/tools/search",
    headers={"Authorization": f"Bearer {os.environ['DEEPSEEK_API_KEY']}"},
    json={
        "query": "DeepSeek API documentation",
        "count": 1,
        "need_content": False,
    },
    timeout=60,
)
response.raise_for_status()
for result in response.json()["results"]:
    print(result["title"], result["url"])
    print(result["summary"])
```

## 引用的数据结构

### schema-search-request

**SearchRequest** — `#/components/schemas/SearchRequest`

- `type`: `object`

- `required`: `["query"]`

- **字段**

  - **`query`** (必填)

    搜索词。支持 `site:`、`-site:`、引号等搜索语法。必须为 1～128 个 Unicode 字符，且不能全为空白。

    - `type`: `string`

    - `minLength`: `1`

    - `maxLength`: `128`

  - **`count`** (可选)

    返回条数，取值在 1 到 50 之间，默认为 10。

    - `type`: `integer`

    - `minimum`: `1`

    - `maximum`: `50`

    - `default`: `10`

  - **`ori_question`** (可选)

    触发搜索的用户原始问题，1～128 个字符。提供该字段有助于更好地理解搜索意图；传 `null` 视为未提供。

    - `type`: `string`

    - `nullable`: `true`

    - `minLength`: `1`

    - `maxLength`: `128`

  - **`localization`** (可选)

    用于优先返回本地化搜索结果的 IP 地址，默认为空字符串。

    - `type`: `string`

    - `default`: `""`

  - **`need_content`** (可选)

    是否在 `content` 中返回网页正文。默认为 `false`；为 `false` 时，`content` 恒为空字符串。

    - `type`: `boolean`

    - `default`: `false`

### schema-search-response

**SearchResponse** — `#/components/schemas/SearchResponse`

- `type`: `object`

- `required`: `["results"]`

- **字段**

  - **`results`** (必填)

    搜索结果；没有匹配结果时为空数组。

    - `type`: `array`

    - **数组元素**

      - 引用: [SearchResult](#schema-search-result) (`#/components/schemas/SearchResult`)

### schema-search-result

**SearchResult** — `#/components/schemas/SearchResult`

- `type`: `object`

- `required`: `["rerank_score","title","url","snippet","summary","content","site_name","site_icon","date","authority"]`

- **字段**

  - **`rerank_score`** (必填)

    排序分数，0～3 分，综合考虑相关性、权威性、时效性等维度。大于等于 1.5 分为优质结果。

    - `type`: `number`

    - `format`: `float`

    - `minimum`: `0`

    - `maximum`: `3`

  - **`title`** (必填)

    搜索结果标题。

    - `type`: `string`

  - **`url`** (必填)

    搜索结果链接。

    - `type`: `string`

  - **`snippet`** (必填)

    短摘要，与 query 相关，通常为 100～200 字符，适用于前端展现。

    - `type`: `string`

  - **`summary`** (必填)

    长摘要，与 query 相关，通常为 600～800 字符，适用于给模型阅读。

    - `type`: `string`

  - **`content`** (必填)

    网页正文。`need_content` 为 `false` 或正文缺失时为空字符串。

    - `type`: `string`

  - **`site_name`** (必填)

    站点名称；缺失时为 `null`。

    - `type`: `string`

    - `nullable`: `true`

  - **`site_icon`** (必填)

    站点图标 URL；缺失时为 `null`。

    - `type`: `string`

    - `nullable`: `true`

  - **`date`** (必填)

    发布时间，统一为 UTC 的 RFC 3339 格式；未知时为 `null`。

    - `type`: `string`

    - `format`: `date-time`

    - `nullable`: `true`

    **示例**

    ```json
    "2026-06-01T00:00:00+00:00"
    ```

  - **`authority`** (必填)

    网页权威性，0～4（`-1` 表示未知）；大于等于 3 为极权威结果。

    - `type`: `integer`

    - `minimum`: `-1`

    - `maximum`: `4`
# 网页抓取

抓取网页，返回页面标题与 Markdown 格式的内容。错误处理和计费说明请参考[网页搜索与抓取指南](https://api-docs.deepseek.com/zh-cn/guides/search.md)。

响应示例仅展示页面内容的摘录。

## 接口

```http
POST /v1/tools/fetch
```

operationId: `fetch`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 请求体

**必填**

### application/json

- 引用: [FetchRequest](#schema-fetch-request) (`#/components/schemas/FetchRequest`)

## 响应

### 200

OK, 返回抓取到的网页内容。

#### application/json

- 引用: [FetchResponse](#schema-fetch-response) (`#/components/schemas/FetchResponse`)

**示例**

```json
{
  "title": "首次调用 API | DeepSeek API Docs",
  "content": "# 首次调用 API\n\nDeepSeek API 使用与 OpenAI/Anthropic 兼容的 API 格式，通过修改配置，您可以使用 OpenAI/Anthropic SDK 来访问 DeepSeek API，或使用与 OpenAI/Anthropic API 兼容的软件。"
}
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
curl --silent --show-error --max-time 60 "https://api.deepseek.com/v1/tools/fetch" \
  --header "Authorization: Bearer ${DEEPSEEK_API_KEY}" \
  --header "Content-Type: application/json" \
  --data '{
  "url": "https://api-docs.deepseek.com/zh-cn/"
}'
```

### Python — requests

```python
# Set DEEPSEEK_API_KEY to your API key before running this example.
import os
import requests

response = requests.post(
    "https://api.deepseek.com/v1/tools/fetch",
    headers={"Authorization": f"Bearer {os.environ['DEEPSEEK_API_KEY']}"},
    json={"url": "https://api-docs.deepseek.com/zh-cn/"},
    timeout=60,
)
response.raise_for_status()
page = response.json()
print(page["title"])
print(page["content"])
```

## 引用的数据结构

### schema-fetch-request

**FetchRequest** — `#/components/schemas/FetchRequest`

- `type`: `object`

- `required`: `["url"]`

- **字段**

  - **`url`** (必填)

    要抓取的网页地址，长度不超过 8192；必须为含 host 的 HTTP/HTTPS URL，且不能携带用户名或密码。

    - `type`: `string`

    - `minLength`: `1`

    - `maxLength`: `8192`

### schema-fetch-response

**FetchResponse** — `#/components/schemas/FetchResponse`

- `type`: `object`

- `required`: `["title","content"]`

- **字段**

  - **`title`** (必填)

    页面标题；缺失时为空字符串。

    - `type`: `string`

  - **`content`** (必填)

    抓取后的 Markdown 正文。

    - `type`: `string`
# OCR

识别 PDF、Word、PowerPoint 文档或图片中的文字，按页返回识别结果。文件不会存入 Files API。限制、错误与计费见 [OCR 指南](https://api-docs.deepseek.com/zh-cn/guides/ocr.md)。

## 接口

```http
POST /v1/tools/ocr
```

operationId: `ocr`

### 服务地址

- `https://api.deepseek.com`

## 身份验证

### 验证方式 1

**bearerAuth**

`Authorization: Bearer <API_KEY>`

```yaml
type: http
scheme: bearer
```

## 请求体

**必填**

### multipart/form-data

- 引用: [OcrRequest](#schema-ocr-request) (`#/components/schemas/OcrRequest`)

## 响应

### 200

OK, 返回每一页的识别结果。

#### application/json

- 引用: [OcrResponse](#schema-ocr-response) (`#/components/schemas/OcrResponse`)

**示例**

```json
{
  "id": "ocr-9b2f4c1e-5d7a-4e3b-8f21-6c0a9d4e7b12",
  "object": "ocr.result",
  "created": 1762790000,
  "purpose": "text_recognition",
  "page_count": 1,
  "pages": [
    {
      "index": 0,
      "text": "DeepSeek API\n\nDeepSeek API 使用与 OpenAI、Anthropic 兼容的 API 格式。",
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "input_tokens": 1536,
    "output_tokens": 412,
    "total_tokens": 1948
  }
}
```

## 代码示例

### curl

```bash
# Set DEEPSEEK_API_KEY to your API key before running this example.
curl --silent --show-error --max-time 300 "https://api.deepseek.com/v1/tools/ocr" \
  --header "Authorization: Bearer ${DEEPSEEK_API_KEY}" \
  --form "purpose=text_recognition" \
  --form "file=@document.pdf"
```

### Python — requests

```python
# Set DEEPSEEK_API_KEY to your API key before running this example.
import os
import requests

with open("document.pdf", "rb") as f:
    response = requests.post(
        "https://api.deepseek.com/v1/tools/ocr",
        headers={"Authorization": f"Bearer {os.environ['DEEPSEEK_API_KEY']}"},
        data={"purpose": "text_recognition"},
        files={"file": f},
        timeout=300,
    )
response.raise_for_status()
result = response.json()
if "error" in result:
    raise RuntimeError(result["error"]["message"])
for page in result["pages"]:
    print(page["index"], page["text"])
```

## 引用的数据结构

### schema-ocr-request

**OcrRequest** — `#/components/schemas/OcrRequest`

- `type`: `object`

- `required`: `["file","purpose"]`

- **字段**

  - **`file`** (必填)

    要识别的文件，需带文件名。支持的格式与限制见 [OCR 指南](https://api-docs.deepseek.com/zh-cn/guides/ocr.md)。

    - `type`: `string`

    - `format`: `binary`

  - **`purpose`** (必填)

    `text_recognition`：不含图片的 Word、PowerPoint 直接提取文字，其他文件逐页识别；`rich_layout_recognition`：所有文件都逐页识别。输出见 [OCR 指南](https://api-docs.deepseek.com/zh-cn/guides/ocr.md#response)。

    - `type`: `string`

    - `enum`: `["text_recognition","rich_layout_recognition"]`

### schema-ocr-response

**OcrResponse** — `#/components/schemas/OcrResponse`

- `type`: `object`

- `required`: `["id","object","created","purpose","page_count","pages","usage"]`

- **字段**

  - **`id`** (必填)

    本次识别的 ID，形如 `ocr-...`。

    - `type`: `string`

  - **`object`** (必填)

    对象类型，固定为 `ocr.result`。

    - `type`: `string`

    - `enum`: `["ocr.result"]`

  - **`created`** (必填)

    识别创建时的 Unix 时间戳（秒）。

    - `type`: `integer`

  - **`purpose`** (必填)

    请求中的 `purpose`。

    - `type`: `string`

    - `enum`: `["text_recognition","rich_layout_recognition"]`

  - **`page_count`** (必填)

    页数，等于 `pages` 的长度。

    - `type`: `integer`

  - **`pages`** (必填)

    每一页的识别结果，按页序排列。

    - `type`: `array`

    - **数组元素**

      - 引用: [OcrPage](#schema-ocr-page) (`#/components/schemas/OcrPage`)

  - **`usage`** (必填)

    - 引用: [OcrUsage](#schema-ocr-usage) (`#/components/schemas/OcrUsage`)

### schema-ocr-page

**OcrPage** — `#/components/schemas/OcrPage`

- `type`: `object`

- `required`: `["index","text","finish_reason"]`

- **字段**

  - **`index`** (必填)

    页码，从 0 开始。

    - `type`: `integer`

  - **`text`** (必填)

    该页的模型原始输出，不做任何清理。

    - `type`: `string`

  - **`finish_reason`** (必填)

    `stop` 表示该页完整识别；`length` 表示输出达到上限，该页文本不完整。

    - `type`: `string`

    - `enum`: `["stop","length"]`

### schema-ocr-usage

**OcrUsage** — `#/components/schemas/OcrUsage`

所有页的 Token 用量，仅供参考，不用于计费。

- `type`: `object`

- `required`: `["input_tokens","output_tokens","total_tokens"]`

- **字段**

  - **`input_tokens`** (必填)

    所有页的 OCR 输入 Token，仅供参考，不用于计费。

    - `type`: `integer`

  - **`output_tokens`** (必填)

    所有页的 OCR 输出 Token，仅供参考，不用于计费。

    - `type`: `integer`

  - **`total_tokens`** (必填)

    `input_tokens` 与 `output_tokens` 之和。

    - `type`: `integer`
