# Langflow 首饰工艺实训预研工作笔记

## 项目目标与分工

依据[领导方案](leader-plan.md)和领导微信，把 Langflow 的工作流与智能体搭建作为现有 AIGC 3D 打印课程的新增实训环节。学生要能自己搭建和修改 Flow，并用学校沉淀的首饰工艺资料进行实训答疑。后续验证提示词辅助创作、2D 设计稿和 3D 作品的对话式改进建议。首轮回报需提供课程可落地的证据，供领导判断新增课时及后续推广价值。

我主抓 AI 效果、Flow 模板与技术验证，给复生兜底补位。与复生对齐课程案例、学校资料、验收口径及演示。平台接入按实际版本验证接口，并与相关同事明确网关、前端和部署分工。把 Langflow 作为 Dify 的候选替代方案，用相同教学任务比较学生编排、知识库接入、运行维护与商用条件，再判断适合替代的范围。

## 截至 2026-12-04 的验证进度

| 项目 | 已验证结果 |
| --- | --- |
| 部署 | 在 `.230:/data/aigc/langflow/docker_example` 通过 SSH 确认 Langflow 与 PostgreSQL 的 Compose 服务。Langflow 为 1.13.5，PostgreSQL 已启用 pgvector 0.8.7，并通过向量距离 SQL 验证 |
| 快速入门与外部调用 | Simple Agent 已在 Playground 返回答案，Python 外部调用已跑通。Calculator 是否参与该次问答需要运行步骤确认 |
| 文件问答 | 原 Basic Prompting 的单文件问答与独立测试 Flow 的双文件问答均返回 HTTP 200，并正确读出虚构资料的编号 |
| `Knowledge Retrieval.json` | 官方模板已导入并运行。使用 Langflow 内置 SQLite 知识库和硅基流动 `BAAI/bge-m3`，一份虚构资料成功入库并召回原文 |
| `Hybrid Search RAG.json` | 官方 Astra DB 版已导入，执行到 Astra DB 时缺少连接配置。改接 PostgreSQL + pgvector 后，独立入库 Flow 成功写入两份虚构资料，混合检索 Flow 对两道问题均返回 HTTP 200，且对应资料在关键词和向量两路均排第一 |
| 端到端工艺 RAG | 珐琅基线已在 PostgreSQL + pgvector 入库 241 块。同配置 12 题对照为纯向量 10/12、混合检索 9/12，作品反馈原型采用纯向量。教研复核待做 |
| 作品反馈 | 官方 deepseek-flash 配合珐琅 pgvector 纯向量检索，六图均生成四维点评和有出处的建议，无图回归通过。引用可追溯，工艺适用性待教研核对。[实验说明](enamel-visual-eval/README.md#三段作品反馈实测) |
| 学生搭建与业务场景 | 已准备学生起始和参考模板、一页实验说明，受控学生环境试走与提示词辅助创作待做 |

## 第一个 Flow

1. 在受信任的管理入口打开 Langflow，进入右上角头像 → **Settings → Model Providers → OpenAI Compatible**。
2. 将 **Base URL** 设为 `https://api.siliconflow.cn/v1`。**API Key** 使用已有的硅基流动 Key。保存后检查模型列表，启用 `deepseek-ai/DeepSeek-V4-Flash`。这个 Key 对应你示例里的硅基流动 API，供应商选择 **OpenAI Compatible**。
3. 回到 **Starter Project**，点 **New Flow** 新建空白流程，拖入 **Chat Input**、**Language Model** 和 **Chat Output**。把 Chat Input 的消息输出接到模型输入，再把模型的响应输出接到 Chat Output 的输入。
4. 在 Language Model 中选择 **OpenAI Compatible** 和已启用的 DeepSeek 模型。如果组件显示 **System Message**，可先填写“你是一个有用的助手”以复现 Python 示例。
5. 打开 **Playground**，发送“你好，请用一句话介绍自己”。收到回复后，换一条输入再次运行。记录模型、版本和结果。从 **Share → Export** 导出模板，取消勾选保存 API Key。

[模型配置](https://docs.langflow.org/bundles-openai-compatible) · [Playground](https://docs.langflow.org/concepts-playground) · [导入与导出](https://docs.langflow.org/concepts-flows-import)

### 使用服务器上的凭据

截图中的入口使用 HTTP。优先通过受信任的管理入口配置凭据，或让运行服务通过环境变量取 Key。当前本地 Docker 示例只为 Langflow 显式传入数据库密码、超级用户密码和配置目录。Compose 的变量文件可供插值，服务需要显式接收对应变量。确认实际部署后，可在 Langflow 服务现有的 `environment` 列表中增加以下两项，并由部署方应用配置。

```yaml
- OPENAI_COMPATIBLE_BASE_URL=https://api.siliconflow.cn/v1
- OPENAI_COMPATIBLE_API_KEY=${OPENAI_COMPATIBLE_API_KEY:?set the SiliconFlow key in .env}
- DEEPSEEK_API_KEY=${DEEPSEEK_API_KEY:-}
```

在 `.env` 中分别设置 `OPENAI_COMPATIBLE_API_KEY` 为硅基流动 Key、`DEEPSEEK_API_KEY` 为 DeepSeek 官方 Key。Compose 将这两个变量按同名传入容器。已有部署也可能使用其他注入方式，先核对启动配置。凭据保留在服务器配置里，测试记录只记错误码和现象。

| 现象 | 先核对 |
| --- | --- |
| 保存供应商时返回 401/403 | Key 是否来自硅基流动、是否已被实际运行服务读取，以及账户权限 |
| 模型列表没有目标模型 | Langflow 保存供应商时会调用模型列表接口。核对可见模型 ID，区分模型发现和聊天请求两个环节 |
| Playground 无输入框或无响应 | 检查 Chat Input → Language Model → Chat Output 的连接，分别定位画布、模型鉴权或网络错误 |

## 下一步计划与验收

单文件与双文件问答可在工作区根目录运行 `python3 demo_file_upload.py` 复测。脚本从相邻 Langflow 仓库的 `.env` 读取密钥，上传两份虚构文本并创建独立的双文件验证 Flow。[验证脚本](demo_file_upload.py) · [文件问答教程](langflow-docs-zh/chat-with-files.md#本项目实测)

| 优先级 | 要做的工作 | 验收与交付 |
| --- | --- | --- |
| P0 · 用同一批资料对照两条检索路径 | 用 2–3 份获准的工艺资料和代表性问题，对照 Knowledge Retrieval 的纯向量召回与 pgvector 版的混合召回。资料未到位时先用标记为虚构的样本 | 记录原文术语、换说法、资料未覆盖三类题的预期出处、Top-k 片段及两路排名。两份虚构资料的冒烟结果只说明链路可运行 |
| P0 · 接通带出处的工艺问答 | 给文档片段保留资料标题和章节、页码或片段编号。把原问题、检索结果和出处传给 DeepSeek | 有依据的问题能返回答复和可核对出处。资料未覆盖时说明依据不足。先在 Playground 验收，再从 Python 复测，导出 Flow 并验证重新导入 |
| P0 · 做成学生搭建实验 | 以学生能在画布理解和操作为准，提供起始 Flow、参考 Flow 和一页实验说明 | 同事能照说明连接或修改一个节点、重跑同一道题并解释变化。交付模板、测试记录和短演示，让领导能判断能否纳入新增课时 |
| P1 · 提示词辅助创作 | 复用工艺资料，按主题、材质和风格生成可进入现有 AIGC 生图环节的提示词，并附相关工艺约束 | 选一个真实设计任务走通从设计输入到生图提示词的演示 |
| P2 · 作品反馈 | 先用 2D 草图或渲染图跑通「可见特征 → 检索学校标准和案例 → 给出改进建议」。之后用 3D 多视图验证外观反馈，几何和可打印性另用专门检测结果验证 | 和教研核对可见证据、引用和建议的可执行性，区分可见事实和推断 |

首轮由已跑通的 Flow 提供技术验证。课堂试点的方案基线是外置向量存储、学生数据隔离、服务端模型凭据及受控文件入口。现有 SQLite 知识库适合快速对照，pgvector 自定义组件适合验证服务端逻辑。学生模板需验证在禁用学生自定义代码的条件下可运行，可采用内置受控组件或由管理员审查并预装组件。用学校资料前，确认允许将检索片段交给当前云模型。网关和 SSE 契约以实际选定的 Langflow 版本验证结果为准。

## 两种已验证的检索路径

- **Langflow Knowledge**。测试知识库 `jewelry_retrieval_demo_b5ab7571` 使用 SQLite。打开 [Knowledge Retrieval](http://192.168.100.230:7860/flow/80d220e7-f2ab-48b9-901f-c494e2e05b5c)，问「失蜡铸造的演示蜡模编号是多少？」，可召回包含 `WX-b5ab7571` 的原文。
- **PostgreSQL 混合检索**。官方 Hybrid Search RAG 的两处 Astra DB 已在测试版替换为 PostgreSQL 自定义组件。独立的入库和检索 Flow 使用 `BAAI/bge-m3` 与实验表 `langflow_hybrid_rag_demo`。检索 Flow 用 DeepSeek 提取关键词，将子串匹配结果和 pgvector 余弦距离排名用 RRF 合并，输出原文及两路排名。[本地组件](pgvector_hybrid_component.py) · [复测步骤](langflow-docs-zh/chat-with-rag.md#本项目实测)

PostgreSQL 使用服务器 Compose 覆盖文件指定的 `langflow-postgres:16-trixie-pgvector` 镜像，复用原数据卷。实验组件使用容器内的数据库连接配置，Langflow 的 Knowledge 默认后端仍为 SQLite。当前样本仅用于检索链路验证。下一步用获准的学校资料评估召回，再把片段交给模型生成有出处的回答。

### 原模板里的 Astra DB

Astra DB Serverless 是 DataStax 基于 Apache Cassandra 提供的托管数据库。支持混合检索的集合可以把向量检索与词法检索结果合并后重排。原模板调用 Astra DB，当前验证版使用 .230 上的 PostgreSQL 和 pgvector，在 SQL 中执行子串匹配、向量检索和排名融合。[Astra DB 产品文档](https://docs.datastax.com/en/astra-db-serverless/databases/create-database.html) · [Astra DB 混合检索](https://docs.datastax.com/en/astra-db-serverless/databases/hybrid-search.html)

## 珐琅问答回归记录

12 月 4 日先用 SQLite 完成初测，随后按要求将同一验收 Flow 切换到 PostgreSQL + pgvector。现行珐琅 Flow 按向量距离召回片段，昨天的混合检索另有独立 Flow。原文直答 4/4、换说法 1/4、资料没覆盖 4/4。后续已用同一语料、分块和 Top-k 补跑对照，纯向量 10/12、混合检索 9/12。P02 两侧均未命中目标章节，已记为待修检索难例。[测试集与维护说明](enamel-rag-eval/README.md) · [飞书汇报 Markdown](2026-12-04-Langflow预研进展.md)

## 与复生同步

- 与复生确认谁提供首批工艺资料和真实问题。建议先拿一份有明确标题和章节的资料、三个代表性问题。
- 给领导的第一份结果包含一段演示、可导入 Flow 和一页结论。演示让同事搭建或改动一个节点，再问一个能回到原文的工艺问题。结论记录 Langflow 的课程适用性、当前证据和下一步依赖。
