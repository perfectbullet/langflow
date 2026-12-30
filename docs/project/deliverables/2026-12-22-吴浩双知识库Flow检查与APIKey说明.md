# 吴浩双知识库 Flow 检查与 API Key 说明

2026-12-22。目标为185网关、Flow `b47c9435-d2b3-4729-8f37-17ce74fa2cd0`，名称 `zj-test-workflow-2026-12-22`。版本接口返回 Langflow 1.14.1。未修改 Flow 或部署；执行一次短问答，生成测试会话 `dual-kb-review-20261222`。

## 检查与实测

- Chat Input 同时连两个 Knowledge 的 search_query，均为 Retrieve、Top K 5，分别选择 `t28_teacherbk` 和 `wuhao_knowledge_base`。
- 两路各自经 Parser 进入 Prompt 的 context_a/context_b；问题进入 question；Prompt → Agent → Chat Output，模型由 LanguageModelComponent 提供。双库连线完整。
- 两个 Parser 均为 `Text: {content}`：虽 Knowledge 开启元数据，Parser 未显式保留文件名、页码等信息。Prompt 可区分 A/B，尚不足以做文件和页码级引用。
- 一个填写 DeepSeek 地址的 OpenAI Compatible 组件没有连线，不参与执行。实际连接的模型节点显示 OpenAI / deepseek-flash；不能仅凭此判断无法运行。
- POST `/lf/api/v1/run/<flow_id>?stream=false` 同时携带平台 Cookie 和已有 Langflow API Key，短问题询问两库首饰工艺因素，HTTP 200，返回非空中文回答，分别标注 A/B，并指出 A 偏系统方法论、B 包含材料/制造/公差/人体工学等内容。证明此样例端到端可运行；未逐条人工核验引用，未单独保存各节点原始召回用于质量验收。
- Prompt 将 A 称为教师教材、B 称为专业知识库。实际 B 是吴浩个人库；可改为个人知识库以便归属清晰。A 本次回答呈现系统方案内容，正式教学前宜核对入库材料。

## API Key 与网关

依据本地 Langflow `cc1c35cbe1` 文档 `docs/docs/Develop/api-keys-and-authentication.mdx`：Langflow API Key 用于程序调用 Langflow API，典型是运行 Flow、上传文件；通常放在 `x-api-key` 请求头。密钥采用创建用户权限，并非某个 Flow 专属，也不是 DeepSeek/嵌入服务密钥。可在设置页删除以撤销。

185网关实测：GET 同一 Flow 只带 x-api-key 返回401、缺少 access_token；平台 langflow_token Cookie 返回200。用户补充的 `docs/backend_longin_langflow_doc.md` 描述先通过 `/auth/token` 兑换网关 access_token，再设置 langflow_token Cookie；与实测一致。调用185的执行接口应同时满足平台网关和 Langflow API 鉴权；本次两者同时携带执行成功。未测试仅Cookie执行是否允许，不推断其必需性。

全部凭据仅运行时读取，记录不保存其值。下一步：可保留现有 Flow，按需调整库标签与 Parser 来源字段，再做分库独有问题和无答案问题验收。

## 用户授权修改与平台 Cookie 单独执行复测

用户授权修改后，通过 GET 获取最新 Flow，保存脱敏备份 `/tmp/wuhao-flow-before-edit.redacted.json`，提交前再次 GET 比较，确认未发生并发修改，再 PATCH 仅提交 data，回读与提交内容一致。

- 两路 Parser 从 Parser 改为 Stringify，以原生表格序列化保留实际返回的正文和元数据，不猜测可用字段。Knowledge 保持 include_metadata=true、include_embeddings=false。
- Prompt 将 B 改称“吴浩个人知识库”，要求区分 A/B，只引用实际存在的文件名、来源和页码，缺失时明确说明。
- 删除无任何连线的 OpenAI Compatible 组件；保留已跑通的模型节点和业务连线。
- 只带平台 langflow_token Cookie、不带 x-api-key，调用同一 v1/run 接口返回 HTTP200、非空中文回答。确认当前185网关链路执行本 Flow 不要求额外 Langflow API Key；此前两者同时携带成功不能证明 API Key 必需。
- 修改后回答包含两个库的文件名、chunk_index，并说明部分片段没有页码。文件/页码引用准确性尚未逐条人工核验，不能据此声称所有页码均正确。

本轮测试会话：`dual-kb-edited-cookie-only-20261222`。下一步用户刷新画布查看；后续可补独有题与无答案题验证。
