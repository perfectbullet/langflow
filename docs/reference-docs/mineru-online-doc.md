# MinerU 智能解析 API 文档

https://mineru.net/doc/docs/index.html

> **原始地址**: https://mineru.net/apiManage/docs
> **抓取时间**: 2026-12-21

---

MinerU 提供两种文档解析 API，满足不同场景需求：

- 🎯 **精准解析 API** — 需填写 Token（API 管理页面自行创建），支持单文件/批量、表格/公式/多格式输出

- ⚡ **Agent 轻量解析 API** — 免登录，IP 限频防滥用，专为 AI Agent 工作流设计

---

## 模式对比

| 对比维度 | 🎯 精准解析 API | ⚡ Agent 轻量解析 API |
|---|---|---|
| 是否需要 Token | ✅ 需要 | ❌ 无需（IP 限频） |
| 接口地址 | `/api/v4/extract/task` 或 `/api/v4/file-urls/batch` | `/api/v1/agent/parse/url` 或 `/api/v1/agent/parse/file` |
| 模型版本 | `pipeline`（默认）/ `vlm`（推荐）/ `MinerU-HTML` | 固定 pipeline 轻量模型 |
| 文件大小限制 | ≤ 200MB | ≤ 10MB |
| 页数限制 | ≤ 200 页 | ≤ 20 页 |
| 批量支持 | ✅ 支持（≤ 200 个） | ❌ 单文件 |
| 输出格式 | Zip 包，其中包含 Markdown、JSON，且可导出为 docx/html/latex | 仅 Markdown（CDN 链接） |
| 调用方式 | 异步（提交 → 轮询） | 异步（提交 → 轮询） |

---

# 🎯 精准解析 API

需填写 Token（API 管理页面自行创建），支持 `pipeline` / `vlm` / `MinerU-HTML` 三种模型，单文件和批量均支持。

## 概述

MinerU 的精准解析 API 专为需要高精度、深层次结构化提取的复杂文档设计。它能够智能识别并处理各类复杂版式、多模态内容（如表格、数学公式、图表、图片、多栏布局等），将文档内容转化为高质量的结构化数据。

**核心特性：**

- **极致精度**：提供行业领先的解析准确性，尤其擅长处理非标准和复杂文档
- **深度结构化**：不仅仅是文本提取，更能深度理解文档的版面和语义，输出包含丰富层级关系的结构化数据
- **多模态支持**：全面支持文本、表格、图片、公式等多种内容类型的精准识别与提取
- **复杂版式适应**：有效应对扫描件、排版混乱、水印干扰等复杂文档场景

**文件限制：**

| 限制项 | 限制值 |
|---|---|
| 文件大小上限 | 200 MB |
| 文件页数上限 | 200 页 |
| 支持文件类型 | PDF、图片（png/jpg/jpeg/jp2/webp/gif/bmp）、Doc、Docx、Ppt、PPTx、Xls、Xlsx |

---

## 1. 单个文件解析

### 创建解析任务

**接口说明**

适用于通过 API 创建解析任务的场景，用户需在 Header 中填写 Token（可在 API 管理页面自行创建）。

注意事项：

- 单个文件大小不能超过 200MB，文件页数不超出 200 页
- 每个账号每天享有 1000 页最高优先级解析额度，超过 1000 页的部分优先级降低
- 因网络限制，github、aws 等国外 URL 会请求超时
- 该接口不支持文件直接上传
- Header 头中需要包含 `Authorization` 字段，格式为 `Bearer + 空格 + Token`

**请求体参数说明**

| 参数 | 类型 | 是否必选 | 示例 | 描述 |
|---|---|---|---|---|
| `url` | string | 是 | `https://cdn-mineru.openxlab.org.cn/demo/example.pdf` | 文件 URL，支持 pdf、doc、docx、ppt、pptx、xls、xlsx、图片、html 多种格式 |
| `is_ocr` | bool | 否 | false | 是否启动 ocr 功能，默认 false，仅对 pipeline、vlm 模型有效 |
| `enable_formula` | bool | 否 | true | 是否开启公式识别，默认 true，仅对 pipeline、vlm 模型有效。对于 vlm 模型，这个参数只会影响行内公式的解析 |
| `enable_table` | bool | 否 | true | 是否开启表格识别，默认 true，仅对 pipeline、vlm 模型有效 |
| `language` | string | 否 | ch | 指定文档语言，默认 `ch`。仅对 pipeline、vlm 模型有效 |
| `data_id` | string | 否 | abc** | 解析对象对应的数据 ID。由大小写英文字母、数字、下划线（_）、短划线（-）、英文句号（.）组成，不超过 128 个字符 |
| `callback` | string | 否 | `http://127.0.0.1/callback` | 解析结果回调通知您的 URL。callback 接口必须支持 POST 方法、UTF-8 编码、Content-Type:application/json |
| `seed` | string | 否 | abc** | 随机字符串，用于回调通知请求中的签名。当使用 callback 时，该字段必须提供 |
| `extra_formats` | [string] | 否 | `["docx","html"]` | markdown、json 为默认导出格式，该参数仅支持 docx、html、latex 中的一个或多个。对 html 文件无效 |
| `page_ranges` | string | 否 | 1-200 | 指定页码范围，格式为逗号分隔的字符串。例如 `"2,4-6"` 表示选取第 2 页、第 4 页至第 6 页 |
| `model_version` | string | 否 | vlm | mineru 模型版本，三个选项：pipeline、vlm、MinerU-HTML，默认 pipeline。HTML 文件需指定为 MinerU-HTML |
| `no_cache` | bool | 否 | false | 是否绕过缓存，默认 false |
| `cache_tolerance` | int | 否 | 900 | 缓存容忍时间（秒），默认 900（15 分钟）。当 `no_cache` 为 false 时有效 |

**Python 请求示例（PDF / DOC / PPT / Excel / 图片）：**

```python
import requests

token = "API管理页面自行创建的token"
url = "https://mineru.net/api/v4/extract/task"
header = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {token}"
}
data = {
    "url": "https://cdn-mineru.openxlab.org.cn/demo/example.pdf",
    "model_version": "vlm"
}
res = requests.post(url, headers=header, json=data)
print(res.status_code)
print(res.json())
print(res.json()["data"])
```

**Python 请求示例（HTML 文件）：**

```python
import requests

token = "API管理页面自行创建的token"
url = "https://mineru.net/api/v4/extract/task"
header = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {token}"
}
data = {
    "url": "https://****",
    "model_version": "MinerU-HTML"
}
res = requests.post(url, headers=header, json=data)
print(res.status_code)
print(res.json())
print(res.json()["data"])
```

**CURL 请求示例：**

```bash
curl --location --request POST 'https://mineru.net/api/v4/extract/task' \
--header 'Authorization: Bearer ***' \
--header 'Content-Type: application/json' \
--header 'Accept: */*' \
--data-raw '{
    "url": "https://cdn-mineru.openxlab.org.cn/demo/example.pdf",
    "model_version": "vlm"
}'
```

**响应参数说明**

| 参数 | 类型 | 示例 | 说明 |
|---|---|---|---|
| `code` | int | 0 | 接口状态码，成功：0 |
| `msg` | string | ok | 接口处理信息，成功："ok" |
| `trace_id` | string | c876cd60b202f2396de1f9e39a1b0172 | 请求 ID |
| `data.task_id` | string | a90e6ab6-44f3-4554-b459-b62fe4c6b436 | 提取任务 id，可用于查询任务结果 |

**响应示例：**

```json
{
  "code": 0,
  "data": {
    "task_id": "a90e6ab6-44f3-4554-b4***"
  },
  "msg": "ok",
  "trace_id": "c876cd60b202f2396de1f9e39a1b0172"
}
```

---

### 获取任务结果

**接口说明**

通过 `task_id` 查询提取任务目前的进度，任务处理完成后，接口会响应对应的提取详情。

**Python 请求示例：**

```python
import requests

token = "API管理页面自行创建的token"
task_id = "上一步创建任务返回的 task_id"
url = f"https://mineru.net/api/v4/extract/task/{task_id}"
header = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {token}"
}
res = requests.get(url, headers=header)
print(res.status_code)
print(res.json())
print(res.json()["data"])
```

**CURL 请求示例：**

```bash
curl --location --request GET 'https://mineru.net/api/v4/extract/task/{task_id}' \
--header 'Authorization: Bearer *****' \
--header 'Accept: */*'
```

**响应参数说明**

| 参数 | 类型 | 示例 | 说明 |
|---|---|---|---|
| `code` | int | 0 | 接口状态码，成功：0 |
| `msg` | string | ok | 接口处理信息，成功："ok" |
| `trace_id` | string | c876cd60b202f2396de1f9e39a1b0172 | 请求 ID |
| `data.task_id` | string | abc** | 任务 ID |
| `data.data_id` | string | abc** | 解析对象对应的数据 ID。如果在解析请求参数中传入了 data_id，则此处返回对应值 |
| `data.state` | string | done | 任务处理状态：`done`（完成）、`pending`（排队中）、`running`（正在解析）、`failed`（解析失败）、`converting`（格式转换中） |
| `data.full_zip_url` | string | `https://cdn-mineru.openxlab.org.cn/pdf/018e53ad-d4f1-475d-b380-36bf24db9914.zip` | 文件解析结果压缩包。非 HTML 文件结果包含 layout.json（中间处理结果）、*_model.json（模型推理结果）、*_content_list.json（内容列表）、full.md（Markdown 结果）。HTML 文件结果：full.md + main.html |
| `data.err_msg` | string | 文件格式不支持 | 解析失败原因，当 `state=failed` 时有效 |
| `data.extract_progress.extracted_pages` | int | 1 | 文档已解析页数，当 `state=running` 时有效 |
| `data.extract_progress.start_time` | string | 2025-01-20 11:43:20 | 文档解析开始时间，当 `state=running` 时有效 |
| `data.extract_progress.total_pages` | int | 2 | 文档总页数，当 `state=running` 时有效 |

**响应示例：**

运行中：
```json
{
  "code": 0,
  "data": {
    "task_id": "47726b6e-46ca-4bb9-******",
    "state": "running",
    "err_msg": "",
    "extract_progress": {
      "extracted_pages": 1,
      "total_pages": 2,
      "start_time": "2025-01-20 11:43:20"
    }
  },
  "msg": "ok",
  "trace_id": "c876cd60b202f2396de1f9e39a1b0172"
}
```

完成：
```json
{
  "code": 0,
  "data": {
    "task_id": "47726b6e-46ca-4bb9-******",
    "state": "done",
    "full_zip_url": "https://cdn-mineru.openxlab.org.cn/pdf/018e53ad-d4f1-475d-b380-36bf24db9914.zip",
    "err_msg": ""
  },
  "msg": "ok",
  "trace_id": "c876cd60b202f2396de1f9e39a1b0172"
}
```

---

## 2. 批量文件解析

### 本地文件批量上传解析

**接口说明**

适用于本地文件上传解析的场景，可通过此接口批量申请文件上传链接，上传文件后，系统会自动提交解析任务。

注意事项：

- 申请的文件上传链接有效期为 24 小时，请在有效期内完成文件上传
- 上传文件时，无须设置 Content-Type 请求头
- 文件上传完成后，无须调用提交解析任务接口，系统会自动扫描已上传完成文件自动提交解析任务
- 单次申请链接不能超过 50 个
- Header 头中需要包含 Authorization 字段，格式为 Bearer + 空格 + Token

**Python 请求示例：**

```python
import requests

token = "API管理页面自行创建的token"
url = "https://mineru.net/api/v4/file-urls/batch"
header = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {token}"
}
data = {
    "files": [
        {"name": "demo.pdf", "data_id": "abcd"}
    ],
    "model_version": "vlm"
}
file_path = ["demo.pdf"]

try:
    response = requests.post(url, headers=header, json=data)
    if response.status_code == 200:
        result = response.json()
        print('response success. result:{}'.format(result))
        if result["code"] == 0:
            batch_id = result["data"]["batch_id"]
            urls = result["data"]["file_urls"]
            print('batch_id:{},urls:{}'.format(batch_id, urls))
            for i in range(0, len(urls)):
                with open(file_path[i], 'rb') as f:
                    res_upload = requests.put(urls[i], data=f)
                    if res_upload.status_code == 200:
                        print(f"{urls[i]} upload success")
                    else:
                        print(f"{urls[i]} upload failed")
        else:
            print('apply upload url failed, reason:{}'.format(result["msg"]))
    else:
        print('response not success. status:{}, result:{}'.format(response.status_code, response))
except Exception as err:
    print(err)
```

**CURL 请求示例（申请上传链接）：**

```bash
curl --location --request POST 'https://mineru.net/api/v4/file-urls/batch' \
--header 'Authorization: Bearer ***' \
--header 'Content-Type: application/json' \
--header 'Accept: */*' \
--data-raw '{
    "files": [
        {"name": "demo.pdf", "data_id": "abcd"}
    ],
    "model_version": "vlm"
}'
```

**CURL 文件上传示例：**

```bash
curl -X PUT -T /path/to/your/file.pdf 'https://****'
```

**请求体参数说明**

| 参数 | 类型 | 是否必选 | 示例 | 描述 |
|---|---|---|---|---|
| `enable_formula` | bool | 否 | true | 是否开启公式识别，默认 true，仅对 pipeline、vlm 模型有效 |
| `enable_table` | bool | 否 | true | 是否开启表格识别，默认 true，仅对 pipeline、vlm 模型有效 |
| `language` | string | 否 | ch | 指定文档语言，默认 `ch` |
| `file.name` | string | 是 | demo.pdf | 文件名，建议带上正确的后缀名 |
| `file.is_ocr` | bool | 否 | true | 是否启动 ocr 功能，默认 false |
| `file.data_id` | string | 否 | abc** | 解析对象对应的数据 ID |
| `file.page_ranges` | string | 否 | 1-200 | 指定页码范围 |
| `callback` | string | 否 | `http://127.0.0.1/callback` | 解析结果回调通知 URL |

---

# ⚡ Agent 轻量解析 API

免登录，IP 限频防滥用，专为 AI Agent 工作流设计。

接口地址：`/api/v1/agent/parse/url` 或 `/api/v1/agent/parse/file`（单文件）。
固定使用 pipeline 轻量模型，输出仅 Markdown（CDN 链接）。

---



## 接口限流策略
提交任务接口 ：单个文件解析--创建解析任务、批量文件解析--文件批量上传解析及批量文件解析--urls批量上传解析共用一个频控，50个文件/分钟。单个用户一天最多允许上传5000个文件，其中html文件最多100个
获取任务结果 ：获取单个任务结果、批量获取任务结果共用一个频控，1000次/分钟
## 温馨提示
为保证服务稳定性，我们保留了根据系统负载动态调整限流策略的权利。请确保上传的文件格式正确，超出限制的请求将被系统拒绝
目前暂无商业化收费计划，感谢您的理解和支持。

## mineru的token
```
<MINERU_API_TOKEN>
```
