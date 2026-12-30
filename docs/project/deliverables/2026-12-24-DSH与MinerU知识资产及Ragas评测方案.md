# DSH、MinerU 教材知识资产与 Ragas 持续评测方案

日期：2026-12-24。范围：本地源码、实际解析文件只读调查与方案设计。未修改业务代码、未运行教材加工或入库 Pipeline、未安装依赖、未调用生成/嵌入/评测模型、未修改远端环境。

**阅读方式：不必通读。先读下面的决策版；其余章节作为字段、源码和评测设计的备查材料。** 本轮新增只读核对：230 版本接口、9 本教材文件完整性、MinerU 用户指定 API/Skill/MCP 文档、本地 deepagents 源码。

## 0. 最新决策版

1. **范围只保留 9 本。** 按用户要求排除 09，不删除原始目录、不再把补齐它列为阻塞。9 本各有非空的 Markdown、content_list、content_list_v2、middle、model、origin.pdf、layout.pdf，JSON 均可解析。
2. **文件齐全不等于内容齐全。** 《金工实习》7 个表格块正文和图片路径为空，应标记待核验；见第 4 节。其他已有非空图片引用未发现文件缺失。
3. **直接复用现有 Knowledge。** 后续在 `http://192.168.100.230:7860/assets/knowledge-bases` 用 Create Knowledge Base 建测试库，存储选择现有 PostgreSQL 后端；由 Langflow 管理索引，不再另建一套独立向量存储。本轮未创建或导入。
4. **Hybrid 暂不作为首轮门槛。** 230 `/api/v1/version` 返回 1.14.1；对应本地 Knowledge PostgreSQL 后端是余弦向量检索，没有关键词召回/融合分支。创建页配置的是库、模型和存储；PostgreSQL/pgvector 不自动赋予该组件 Hybrid。后续若基准暴露术语检索问题，再评估关键词召回与融合。
5. **JSON 做资产，清洗后的文本加来源用于检索。** 快速验证上传 Markdown 最直接；正式资产从 content_list_v2 + middle 标准化，输出带 chunk_id、页码、章节和图表引用的记录，经 DataFrame/Knowledge 导入。不要直接把 MinerU 原始 JSON 文件当成已经适配好的 Knowledge 数据。
6. **教材图片先作为可追溯资源。** Knowledge 当前上传/检索链路面向文本；Markdown 的 `images/xxx.jpg` 不会因上传 MD 自动上传相邻目录、分析图片或建立图像索引。先检索图注/关联正文，再返回图片引用；需要视觉判断时交给独立 VLM 步骤。
7. **MinerU API/MCP/Skill 都是解析接入方式。** 现有文件无须重解析；现有 `pdf-parser-test/test_mineru_precision.py` 已保留 ZIP、JSON 和图片，可复用。后续需要 Agent 自主调用解析时，可接 Langflow MCP；本轮没有给 Codex 安装 Skill。
8. **deepagents 是后续首选试验候选，DSH 保留参考。** 本地 deepagents `033dd332eca0`、SDK 0.7.25，基于 Python/LangChain/LangGraph，和当前 Python RAG/评测衔接较直接；但仍有文件系统、子 Agent、上下文等 middleware，不能未经测量断言运行更轻。两者都不替代资产库或在线 Knowledge。
9. **2D/3D 平台只消费能力。** 2D 页面传当前图片、提示词和作品 ID，用于提示词指导/图像建议；3D 页面传模型 ID、版本和真实几何指标，用于工艺解释/检查建议。截图和渲染图不能代替壁厚、孔径、拓扑测量。生成、修复、拆解等操作仍走已有业务任务接口。
10. **当前只做一个小闭环。** 一章教材 + 一组真实图表 → 标准资产样例 → 现有 Knowledge 测试库 → 真实检索证据 → Ragas 审核基准。DSH/deepagents 不进入这一步的前置条件。

首版资产落地为 **JSONL + 媒体文件清单**，至少保存 document_id、asset_version、block_id、章节、页码、text、media_refs 和 origin_refs；检索导出再增加 chunk_id。第 6 节的完整逻辑模型是扩展参考，不要求首轮全部建表。

### 本轮补查证据与边界

- 230：健康接口正常，版本接口返回 `1.14.1`；`auto_login` 返回 403，未取得管理登录态。未读取该用户实际库配置、未创建 Knowledge、未修改 Flow；检索与图片能力的具体结论依据本地对应维护源码，线上实际配置/行为仍需目标测试库验证。
- Hybrid：[PostgresBackend._similarity_search](/home/zj/aigc/langflow/src/lfx/src/lfx/base/knowledge_bases/backends/postgres.py:647) 生成 query embedding 后按 cosine distance 排序，没有全文检索/BM25/RRF 分支；[Knowledge](/home/zj/aigc/langflow/src/lfx/src/lfx/components/files_and_knowledge/knowledge.py) 当前调用 similarity_search。其他独立组件或 Astra 模板的 Hybrid 不能当成此入口已具备的能力。
- 图片/JSON：[Knowledge 上传格式](/home/zj/aigc/langflow/src/frontend/src/modals/knowledgeBaseUploadModal/constants.ts) 不含 png/jpg；[extract_text_from_bytes](/home/zj/aigc/langflow/src/lfx/src/lfx/base/data/utils.py:320) 对 PDF 用 pypdf、DOCX 用段落提取，其他内容按 UTF-8 解码。[kb_helpers](/home/zj/aigc/langflow/src/backend/base/langflow/api/utils/kb_helpers.py) 的上传摄取链路使用该函数。因此“允许 .json 文件”不代表能识别 MinerU schema 并逐块保留结构。
- API：[用户指定 MinerU 接口文档](https://mineru.net/apiManage/docs) 中 `enable_table/enable_formula/is_ocr/model_version` 是解析配置，`data_id` 可关联业务来源，`task_id/batch_id` 关联任务，`full_zip_url` 用于取完整产物。任务响应 JSON 不等于 ZIP 内的 content_list/middle schema；后者继续以真实文件版本为准。后续若经该云 API 重解析《金工实习》272 页输入，需要处理当前 200 页限制并保留页映射，不能原样交给轻量模式。
- [现有精准解析脚本](../../../pdf-parser-test/test_mineru_precision.py)：上传、任务恢复查询、ZIP 下载/解包，保留结构文件和图片；[轻量脚本](../../../pdf-parser-test/test_mineru.py) 主要面向 Markdown。复用精准模式的产物获取边界即可，无需为了标准化再引入一个解析框架。本轮只读源码，未读取 .env 或重新上传教材。
- MCP：[Langflow 1.14.x MCP 客户端文档](https://docs.langflow.org/mcp-client) 支持注册 HTTP/STDIO 服务并将工具接到 Agent；[官方 MinerU MCP](https://github.com/opendatalab/MinerU-Ecosystem/blob/main/mcp/README.md) 提供文档解析工具。但远程 MCP 不能直接读取本机 `/home/zj/...` 文件，需要可访问 URL 或显式上传；容器内本地路径也要按实际挂载处理。
- 用户给出的远程 MCP JSON 里 `env.MINERU_API_TOKEN` **不能直接当作已验证的 Langflow 鉴权配置**。本地 [MCP 连接代码](/home/zj/aigc/langflow/src/lfx/src/lfx/base/mcp/util.py) 仅在 STDIO 分支把 env 交给子进程；HTTP 分支发送 URL/headers。托管地址 `https://mcp.mineru.net/mcp` 的 token 传递机制需按其服务说明实际验证，不擅自把 env 转成一个臆测 header。本轮未做 MCP 握手或文档解析实测。
- [MinerU Skill](https://github.com/opendatalab/MinerU-Ecosystem/blob/main/skills/SKILL.md) 主要描述 CLI 安装、调用与处理步骤，依赖 `mineru-open-api` 和命令执行能力。它不是可直接拖进 Langflow 的节点；Langflow 中更适合复用 API/MCP。DSH/deepagents 将来可按各自的 Skill 加载规则接入其说明与受控工具，不能认为复制一份 SKILL.md 就具备实际解析能力。
- deepagents：[本地组装入口](/home/zj/learn_something/deepagents/libs/deepagents/deepagents/graph.py) 接收 tools、skills、backend、checkpointer、store，最终调用 LangChain create_agent；[依赖版本](/home/zj/learn_something/deepagents/libs/deepagents/pyproject.toml) 为 SDK 0.7.25。持久化取决于配置 checkpointer/store，不能视为默认已有跨进程任务恢复。无需直接运行完整 CLI/Web 产品；也不要把其依赖直接装入现有 Langflow 容器。
- 本地 [llm-wiki 示例](/home/zj/learn_something/deepagents/examples/llm-wiki/README.md) 有 raw/wiki/index/log 的知识整理思路，但引入 Context Hub/LangSmith sandbox 等依赖，不符合本轮尽量复用现有 Knowledge 的目标，不直接照搬。
- Agent 选型建议只比较同一批业务用例的集成成本、工具调用、流式、状态恢复、延迟和成本，当前没有进行 DSH/deepagents 性能测试。参见 [Deep Agents 官方定位](https://docs.langchain.com/oss/python/deepagents/overview)。

## 1. 结论与实施顺序

本次主线调整为：**先把数据资产做好，再建设知识库，最后用 Ragas 建立持续评测机制。** 此前“先做 Agent 调双库”的建议后移；它可作为知识库稳定后的消费端验证。

1. DSH 当前源码没有发现完整的教材知识库产品或专用知识库 SDK。它有 Agent、工具、文件检索、Skill、会话持久化和会话检索，可通过工具调用外部 RAG。DSH 不需要成为教材存储中心。
2. MinerU 解析结果是多个层次的同源产物，不能把 Markdown、V1、V2、middle 和 model 当作五份独立资料重复入库。
3. 原始文件保持不变，建立独立于 MinerU、Langflow 和向量模型的标准资产模型，再由标准资产生成检索 chunk、向量索引和评测输入。
4. 优先复用现有 PostgreSQL + PGVector 和 Langflow Knowledge；正式批量导入前，验收元数据保留、独立来源去重、版本更新与引用回查。
5. Ragas 用于生成候选题和辅助评估。候选题经人工审阅才能成为基准；检索证据必须来自当次真实检索，不能用标准证据冒充。
6. 当前无需新建 Neo4j、独立向量库、MCP Server、消息队列或第二套知识库平台。

## 2. 调查依据与边界

- workflow：[工作台账](../../../WORK_STATUS.md)、当日协作建议（本地记录）、[leader 方案](../plans/leader-plan-v2.md)、[已有评估入门安排](2026-12-21-教师知识库与Datasets评估入门安排.md)。
- DSH：`/home/zj/deepseek-harness`，HEAD `b150a551b8d465e31e418e1b2eaf5e79bbb7d28e`。检索并阅读 `packages`、Python SDK、架构文档，以及本地额外的 `plugins`、`scratch-plugin` 相关源码。后两者未发现额外知识库实现；不把未跟踪目录当成上游发布能力。
- Langflow：`/home/zj/aigc/langflow`，HEAD `c000be45b6`。源码分析不代表 185 或 230 的实际部署已经具备相同行为。本轮未查询线上服务。
- 教材根目录：`/home/zj/ZengKingMorphe/Digital-Human-Disciplinary-Dataset/Jewelry_Crafts_Dataset/jewlry_crafts_mineru_result`。
- 裁剪样本：[data/珐琅工艺-page20](../../../data/珐琅工艺-page20)。它是独立测试输入，不代表完整教材，也不应并入正式教材数量。
- 检查内容：JSON 结构及计数、V1/V2 对应、图片路径存在性、PDF 页数及首页尺寸、部分实际文本和表格。没有逐页核验 OCR、章节、图片语义、表格数值或原教材是否完整扫描。

## 3. DSH 是否有知识库

### 3.1 已有能力及其含义

| 能力 | 实际代码 | 存储与使用方式 | 和教材知识库的区别 |
| --- | --- | --- | --- |
| 文件读查 | `packages/fs/tool-fs/src/read.ts`；`packages/fs/tool-fs-search/src/grep.ts`、`glob.ts` | 按需读文件、按路径查找、通过 ripgrep 正则检索正文，结果进入工具调用链 | 不提供文档摄取、向量嵌入、语义召回、教材版本和引用治理 |
| 工作区规则 | `packages/context/agent-instructions/src/index.ts` | 加载 AGENTS.md 类文件，基线和变更进入可重建的会话上下文 | 用于行为约束，不适合塞入整套教材 |
| Skill | `packages/skill/skill/src/index.ts`；`skill-filesystem/src/index.ts`；`tool-skill/src/index.ts` | 注册/发现目录、摘要先展示，按名称加载完整说明与资源基址 | 是操作知识与指令的发现加载机制，不是向量知识库 |
| 文件引用 | `packages/context/file-reference-local/src/index.ts` | 工作区文件候选和引用发现，配合 read 使用 | 路径发现不等于语义检索 |
| Session | `packages/core/session/src/index.ts`；`packages/session/` | 追加事件日志；按启用的 provider 存 JSONL 或 SQLite，并投影模型历史 | 保存交互事实，不应承担当作权威教材目录的职责 |
| Session Query | `packages/session-query/session-query/src/index.ts`；`session-query-sqlite/src/index.ts`、`schema.ts` | 会话/事件读取、关系追踪；SQLite FTS5 检索会话文本 | 检索对象是会话，不是导入的教材；没有教材向量索引 |
| Web | `packages/web/tool-web/` 及 provider | 搜索或抓取外部网页 | 不构成本项目的本地教材库 |
| 工具扩展 | `packages/core/tools/src/index.ts`、`schema.ts` | `defineTool` 定义参数/输出，`ctx.tools.register()` 注册，执行结果进入工具链与会话记录 | 可作为调用现有 RAG 的接入点 |

特别核查：`packages/bundle/base/cordis.patch.yml` 中会话检索配置为 `path: ':memory:'`、`openAt: never`。即默认组合挂载读取服务，但关闭全文搜索；不能因为有 FTS5 实现就说默认运行已启用搜索。实际能力还取决于 profile、bundle 和 overlay。

代码入口：

- [DSH 架构](/home/zj/deepseek-harness/docs/architecture.md)
- [工具注册与执行](/home/zj/deepseek-harness/packages/core/tools/src/index.ts)
- [文件正文检索](/home/zj/deepseek-harness/packages/fs/tool-fs-search/src/grep.ts)
- [Skill 注册表](/home/zj/deepseek-harness/packages/skill/skill/src/index.ts)
- [会话检索接口](/home/zj/deepseek-harness/packages/session-query/session-query/src/index.ts)
- [会话全文索引](/home/zj/deepseek-harness/packages/session-query/session-query-sqlite/src/schema.ts)
- [默认组合](/home/zj/deepseek-harness/packages/bundle/base/cordis.patch.yml)

### 3.2 SDK 的定位

DSH 有 Python 与 TypeScript SDK，都是通过 stdio JSON-RPC 驱动 Harness runtime 的客户端。它们面向运行 Agent、会话与通知，不是知识库摄取/查询 SDK。

- [Python SDK 总览](/home/zj/deepseek-harness/python/README.md)
- [Python SDK 接口](/home/zj/deepseek-harness/python/sdk/README.md)
- [TypeScript SDK](/home/zj/deepseek-harness/packages/sdk/client/README.md)

没有在本次检查范围发现专用的教材 KnowledgeBase、embedding pipeline、PGVector provider 或 Ragas 集成。结论限定于上述本地提交，不外推到其他产品或未来版本。

### 3.3 将来如何使用本项目知识库

推荐在 Langflow 检索稳定后，让 DSH 的薄工具插件调用同一受控检索入口。先复用已有 Flow/API；不要先给 DSH 建另一套入库与向量存储。

建议工具契约（待实现）：

- `search_jewelry_knowledge(query, allowed_kb_alias, top_k)`：返回证据文本、chunk_id、文档名、来源版本、页码、章节和图片/表格引用。
- 有实际需要后再加 `get_knowledge_source(chunk_id)`：定位原文、页和媒体资源。
- 如现有子 Flow 只返回最终答案，可以先调用它验证集成；但此路径不能单独完成检索质量评估。应另提供当次检索证据输出。
- 教材 ID/库别名是业务参数，数据库账号、连接串和权限从服务端受控配置取得。学生归属由既有网关/后端校验，不让模型自行声明身份或指定任意数据库/集合。
- 工具体通过现有执行流水线返回结果并传递取消信号。模型可见的证据要在会话中可追踪；Session 记录一次使用，不替代资产库。

## 4. 实际教材盘点

### 4.1 完整目录检查结果

目录名原有 10 个，目前可读取解析产物的有 9 个。按用户最新要求，`09首饰效果图表现/vlm/` 从本轮资产范围排除，不删除目录，也不再要求补齐。下表只列本轮 9 本。

| 教材 | PDF/JSON 页数 | V1 内容块 | 图片块 | 表格块 | images 文件 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 01 珐琅工艺 | 150 | 1,708 | 474 | 0 | 474 |
| 02 珠宝手绘效果图表现 | 128 | 2,609 | 948 | 57 | 1,005 |
| 03 首饰设计与创意方法 | 158 | 1,525 | 411 | 1 | 412 |
| 04 玉石雕刻工艺 | 136 | 1,523 | 409 | 0 | 409 |
| 05 首饰雕蜡工艺 | 182 | 2,998 | 1,266 | 1 | 1,267 |
| 06 首饰设计表现 | 200 | 3,598 | 1,240 | 1 | 1,241 |
| 07 首饰金属工艺 | 132 | 1,509 | 661 | 8 | 669 |
| 08 宝石镶嵌工艺 | 140 | 1,929 | 672 | 0 | 672 |
| 10 金工实习 | 272 | 3,625 | 837 | 39 | 888 |
| **当前可读合计** | **1,498** | **21,024** | **6,918** | **107** | **7,037** |

补充检查：

- 9 份 `middle.json` 均报告 MinerU `2.7.6`、backend `vlm`。
- 每份 origin.pdf 页数与 middle 的 `pdf_info`、V2 外层数组长度一致。首页 PDF MediaBox 尺寸与 middle `page_size` 一致。
- 将 V2 按页展开后，与 V1 的块类型映射、页索引和 bbox 逐项一致，合计 21,024 项未发现对应差异。这个事实只适用于本批数据，不可作为未来版本的无条件假设。
- 复查 9 本各有非空 `.md`、`_content_list.json`、`_content_list_v2.json`、`_middle.json`、`_model.json`、`_origin.pdf`、`_layout.pdf`，JSON 均可解析。已有非空 V1 图片路径、Markdown 引用及其他 JSON 的非空图片文件引用未发现缺失或零字节文件。这不涵盖识别内容正确性和图片实际解码质量。
- **新增内容缺口**：《金工实习》V2 的 `/35/0`、`/64/0`、`/138/0`、`/139/0`、`/140/0`、`/167/0`、`/258/0` 为 table，`html` 为空、image_source.path 为 `images/`（没有文件名）；对应 V1 的 img_path 也为空。分别位于 PDF 第 36、65、139、140、141、168、259 页。应标记为 7 个待核验表格，不能把它们计为可用表格内容，也不能断言“所有图片/表格引用完整”。本轮未从 PDF 补裁剪或重新 OCR。
- 《金工实习》另有 12 个公式块；19 个图片文件未被 V1 的 `img_path` 引用，其中 12 个文件名可在 middle 中找到，7 个未在本次检查的 middle/model/MD 中找到。保留原文件，先核对用途，不能直接删成“垃圾图片”。
- images 目录含表格裁剪等资源，文件数不等于插图数；文件名即使类似哈希，也需实际计算校验和后才能作为内容寻址标识。

### 4.2 裁剪样本与正式教材的差异

样本实际有 20 页、196 个 V1 内容块、41 个图片文件；没有 table 块。**表格设计依据补查了《珠宝手绘效果图表现》和《金工实习》的实际文件，不能以样本无表格推断全库无表格。**

样本 `珐琅工艺-page20-layout.json` 的根对象实际是 `pdf_info`、`_backend`、`_effort`、`_ocr_enable`、`_version_name`，属于 middle 类结构；版本为 `3.4.4`、backend `hybrid`、OCR 开启。完整教材为 `2.7.6/vlm`，因此应按结构与元信息选适配器，不能仅靠文件名认定格式。

样本部分 model/丢弃页眉含 `The quick brown fox jumps over the lazy dog.`，完整《珐琅工艺》model 中未发现该字符串。结合人为测试样本背景，应视为待核验的测试/识别异常，不把它作为教材事实或自动认定为正式数据问题。

裁剪件应登记 `is_sample=true`、独立输入校验和、父教材关系和显式页映射。样本页索引属于样本 PDF；未建立页映射前，不自动当作原教材同号页。

## 5. MinerU 文件之间是什么关系

```mermaid
flowchart LR
    PDF[origin.pdf 原始输入] --> M[model.json 模型分析结果]
    M --> MID[middle 类结构 阅读顺序与语义块]
    MID --> V1[content_list V1 扁平内容]
    MID --> V2[content_list V2 按页富结构]
    MID --> MD[Markdown 阅读与文本展示]
    MID --> IMG[images 裁剪资源]
    PDF --> LP[layout.pdf 版面诊断展示]
    MID -.版面定位.-> LP
```

图表达逻辑层次；不同版本/后端的内部生成步骤可能不同，并不表示所有文件都可仅用前一个文件无损重建。

| 文件 | 本批实际信息 | 适合用途 | 不能直接假定的内容 |
| --- | --- | --- | --- |
| `.md` | 可读正文、标题、图片相对路径、表格 HTML/公式等序列化内容 | 人工审阅、展示、辅助文本对照 | 不能单靠它可靠还原页码、坐标、完整层级和资源关系 |
| `_content_list.json` | 扁平块列表；`type`、`bbox`、`page_idx`；text/text_level、list_items、img_path、caption、table_body 等 | 页码/类型映射、交叉校验、旧格式适配入口 | 不是另一份独立教材；text 也可能是标题 |
| `_content_list_v2.json` | 外层按页，内层按块；`title/paragraph/list/image/table` 等；内容内有行内文本/公式、图注脚注和表格 HTML | 本批标准化的主语义输入，保留富结构 | 块不一定显式带 page_idx；用外层页面位置并和 middle 核对 |
| `_middle.json`；样本的 `-layout.json` | `pdf_info`、page_size/page_idx、para_blocks/discarded_blocks、lines/spans、index；样本另有 preproc_blocks/merge_prev | 原始定位、行/span 溯源、丢弃内容、阅读顺序核查 | 不把 preproc 和 para 两套块重复导入；跨层 index 不是统一主键 |
| `_model.json` | 本批为按页的模型检测/识别列表，含 type、bbox、angle、content | OCR/版面误差诊断与人工回溯 | 模型原始输出不等于清洗后的权威正文，不应再次独立入库 |
| `_origin.pdf` | 本次解析的输入 PDF | 引用回查、人工核验与来源校验和 | 文件名叫 origin 不证明它是完整出版物或未裁剪扫描 |
| `_layout.pdf` | 版面诊断 PDF | 人工核查检测框和阅读顺序 | 不作为第二份正文入库；本轮未逐页视觉验收其覆盖内容 |
| `images/` | 图片块、表格等对应的裁剪资源 | 图表展示、证据回查、后续可选视觉描述 | 单有图片路径不表示已建立图片语义检索能力 |

坐标有三套，必须明确区分：

- V1/V2：本批为页面归一化约 `0–1000` 坐标。
- model：本批 bbox 为约 `0–1` 浮点坐标。
- middle：本批 bbox 对应 `page_size` 的页面坐标；与抽查 PDF 尺寸一致，但不能含糊称为图片像素。
- 统一存 `[x0,y0,x1,y1]` 的 `bbox_norm`（0–1）和原始 bbox/坐标系；middle 用页面宽高转换，V1/V2 除以 1000。保留旋转信息及映射方法，PDF 显示坐标转换另行验收。
- 阅读顺序优先保留解析顺序，不简单按 y/x 重新排序双栏页面；跨文件用页、类型、文本/资源、位置匹配，记录匹配依据与置信程度。

当前 MinerU 官网已采用新的 4.x ModelJson/MiddleJson 协议，不能把它直接套到本批 2.7.6/3.4.4 数据。适配层识别实际形状、backend 和 producer 版本，未知结构明确报告。参见 [MinerU 当前输出协议](https://opendatalab.github.io/MinerU/reference/output_files/)。

## 6. 统一数据模型：资产与检索索引分开

### 6.1 最小实体及关系

| 实体 | 建议字段 | 关键约束 |
| --- | --- | --- |
| Document | document_id、title、edition、作者/出版信息（未知可空）、subject_tags、来源与使用授权说明 | document_id 为登记的逻辑 ID，不依赖可改名目录；后续不同解析版本归于同一教材 |
| SourceRevision / ParseRun | source_revision_id、source_pdf_sha256、parse_run_id、producer_version、backend、配置、输入范围、is_sample、文件清单和校验和 | 原文件修订与同一文件重跑解析分开；每次解析有独立 run |
| Page | page_id、parse_run_id、page_idx、pdf_page_number、printed_page_label、page_size、rotation、source_page_mapping | page_idx 从 0 开始，PDF 展示页从 1 开始；印刷页保留字符串，不强制统一偏移 |
| Section | section_id、parent_id、title_raw/title_normalized、level、start/end、origin_refs、review_status | 层级来自规则/审核；不把 MinerU text_level 当成可信章节树 |
| Block | block_id、page_id、order_index、type、text_raw/text_clean、inline_spans、bbox_norm、source_bbox、section_id、role、quality_flags、origin_refs | 正文、标题、列表、图、表、公式、页眉页脚都保留；是否参与检索独立标记 |
| MediaAsset | asset_id、relative_uri、checksum、mime、size、source_refs | 大文件留受控文件存储，数据库记录路径与元数据；一张资源可有多个使用位置 |
| Relation | from_id、relation_type、to_id、origin_refs、method、review_status | 用于 caption_of、footnote_of、continues、illustrates、derived_from；规则推断的关系不得伪装原生关联 |
| Chunk | chunk_id、asset_version、chunk_policy_version、text、section_path、source_spans、block_ids、media_refs、quality_status | chunk 是派生视图；source_spans 保存有序 block/字符范围，支持跨页回查 |
| IndexBuild | index_version、chunk_set_version、embedding model/provider/revision、dimensions、metric、检索配置、发布状态 | 与 chunk 主体分离；重算向量不改变原文，换模型不覆盖旧配置 |

为避免首版表过多，Block 的图片/表格详情、Relation 和 source_spans 可先存 JSONB；逻辑关系与校验约束保持不变。JSON/JSONL 导出是可移植资产交换格式，PG 是可选的查询落地，两者以同一 asset_version 对齐。

图表的内容要额外保留：

- 图：图片资源、原始图注/脚注、出现位置、关联正文。缺图注则记空；将来生成的视觉描述另存为 generated annotation，带模型/提示词/审阅状态，不改写原始证据。
- 表：原始 HTML、裁剪图、caption/footnote；后续可生成带行列头、rowspan/colspan 的单元格模型。文本检索投影应保留列头/单位，不能只提取散乱数字。
- 公式：原始 LaTeX、上下文和可用裁剪引用，不先做未经审核的数学“修正”。

### 6.2 ID、版本与溯源

- document_id：首次登记后稳定；目录重命名不换 ID。
- source_revision_id：关联输入 PDF 校验和；parse_run_id 标识特定解析产物。样本与完整件不能因正文相似合并。
- block_id：在同一 parse_run 内以 page_idx 和确定顺序生成；跨解析重跑允许变化，通过显式映射连接，不承诺 bbox/顺序变化后仍是同一 ID。
- chunk_id：由资产版本、切分策略及有序来源范围确定；正文哈希是去重参考，不代替来源身份。
- origin_refs：至少有 `artifact_uri`、`artifact_sha256`、`json_pointer`，另存 v1/v2/middle 的对应关系。raw 与 clean 不互相覆盖。
- embedding_id / index row ID：结合 chunk_id 和 embedding profile；同一正文可复用嵌入计算，但各教材引用/权限仍独立。

实际溯源示例：完整《珐琅工艺》的 `page_idx=4` 上有印刷页码 `013 `；PDF 展示页为 5。应记录这三个值，不能对外直接称“第 4 页”或把整本书都机械加同一个印刷页偏移。

一个块可有如下来源形态（为字段设计示意，ID 和指针需由适配时确定）：

```json
{
  "block_id": "<parse_run_id>/p0000/b0000",
  "type": "paragraph",
  "page_idx": 0,
  "pdf_page_number": 1,
  "printed_page_label": null,
  "text_raw": "珐琅——手工艺皇冠顶端的明珠，人类智慧的结晶。",
  "text_clean": "珐琅——手工艺皇冠顶端的明珠，人类智慧的结晶。",
  "section_id": null,
  "origin_refs": [
    {"artifact_uri": "01珐琅工艺_content_list.json", "json_pointer": "/0"},
    {"artifact_uri": "01珐琅工艺_content_list_v2.json", "json_pointer": "/0/0"}
  ],
  "quality_flags": [],
  "review_status": "unreviewed"
}
```

### 6.3 不能省掉的质量整理

1. **章节树。** 抽查《珐琅工艺》《珠宝手绘效果图表现》《金工实习》，V2 title 的 level 全为 1，分别有 268、600、719 项。结合目录页、章节编号、正文连续性和位置恢复层级；目录中的“第 X 章”不作为正文第二份章节内容。低置信条目人工复核。
2. **术语。** 实际列表有“珠琅”等可疑识别，保留 raw，clean 的纠错必须有规则/审核依据；先做受控术语表，不让模型静默全书改写。
3. **数值/单位。** 实际金属色卡表有 `750%`、`999%。` 等待核验内容，不能据常识自动修成标准值；涉及纯度、温度、厚度等应对照 PDF 后发布。
4. **页眉页脚与边注。** 保留作来源/页码资料，默认不混入检索正文。不能把所有 header 一刀切删除，因为错误分类可能包含章节标题。
5. **图文关系。** 原生 caption 优先，邻近匹配只作为候选；多图、跨页图、整页图保留不确定关系。
6. **适用范围。** 《金工实习》含铸造、锻压、焊接等通用金工内容，不应全部当成珠宝专用工艺标准；每条工艺结论保留材料/工艺条件与出处。

## 7. 面向更多教材的处理流程设计

```text
登记输入与文件清单
  → 识别解析版本/结构
  → 标准化 Page / Block / Media / 原始引用
  → 结构和资源完整性检查
  → 章节、术语、图表、页码与高风险数值审核
  → 发布标准资产版本
  → 生成可回溯 Chunk
  → 导入测试 Knowledge / PGVector 并回读
  → 固定文本 RAG 基线
  → Ragas 候选题 → 人审基准 → 持续回归
```

这是后续阶段设计，本轮没有实现这些处理步骤。

| 阶段 | 输入/输出 | 批量处理要点 |
| --- | --- | --- |
| Inventory | 原目录 → manifest、缺件/版本/资源报告 | 不要求固定教材名；识别空目录；输入文件不可变 |
| Normalize | 已知结构 → 标准 entities/relations | 为 2.7.6/vlm 与 3.4.4/hybrid 分别适配，未知版本保留原件并报告 |
| Curate | 标准数据 → 审核修订、质量报告 | 规则可追踪；补图注/修数值等动作留修订记录；异常不默默跳过 |
| Publish | 审核数据 → asset_version | 待审核数据与已发布数据分开，不覆盖上一版可用资产 |
| Chunk/Index | 已发布资产 → chunk_set/index_version | 一次一套切分与向量配置，支持重复执行不新增重复记录 |
| Evaluate | 固定资产/索引/Flow → 逐题结果与差异 | 记录配置、真实上下文、失败与成本；对比一次只变一个因素 |

建议首版用普通离线脚本/命令和 JSONL/JSONB，不引入工作流调度平台。每本书、每阶段记录 input hash、配置 hash、状态、输出清单和错误；批次失败可以只重跑受影响文档。较大步骤写临时输出、校验后再发布，保留上一版，避免半完成数据成为在线知识。

重复导入要区分：同一次产物重跑应幂等；同文档修订应生成新版本；不同文档相同段落应保留两个来源。更新/撤回按文档来源和版本定位，不能仅按正文删除。

## 8. PostgreSQL + PGVector 与 Langflow 衔接

### 8.1 存储分工

- 原 PDF、images 和 MinerU JSON：先继续用受控文件目录，manifest 管理相对 URI、校验和与版本。不必立即引入对象存储。
- 标准资产：首版保存 JSONL 和媒体清单，独立于在线检索索引；如果后续出现明确的结构化资产查询需求，再评估 PG 普通字段 + JSONB 落地，本轮不新增业务 schema。不要直接写 Langflow 的内部管理表冒充创建 Knowledge。
- 向量索引：优先由现有 Knowledge 后端管理；记录 chunk_id 与其内部文档/向量 ID 的对应。若将来确实自管索引，再建立独立表，不和 Langflow 内部结构混写。
- 已有用户隔离、教师共享与发布链路继续复用后端设计；资产版本不取代权限边界。

现有台账有 PGVector + BAAI/bge-m3、1024 维的验证记录，可作候选起点；正式目标环境仍要核对模型、维度、集合和连接。不同模型即使维度相同也不能混用同一检索空间。此规模先建立正确性与延迟基线，再决定是否需要 HNSW 等索引调优。

### 8.2 本地源码确认的接入点

1. [Data 转 LangChain Document](/home/zj/aigc/langflow/src/lfx/src/lfx/schema/data.py:189)：`text_key` 对应 page_content，其余字段作为 metadata。可复用这个边界，不要在标准模型中绑定 LangChain 类型。
2. [Split Text](/home/zj/aigc/langflow/src/lfx/src/lfx/components/processing/split_text.py)：`clean_output=True` 会去掉元数据。若使用它，应保持关闭并验证元数据；已标准切分的 chunk 不再无条件二次切分。
3. [Knowledge 入库转换](/home/zj/aigc/langflow/src/lfx/src/lfx/components/files_and_knowledge/knowledge.py:1164)：可选向量化列/identifier 列，其他列会转字符串后保留；嵌套对象不能假定无损保持原类型。
4. Knowledge 默认 `_id` 来自向量化正文哈希；配置 identifier 列时改为 identifier 内容的哈希。建议仅把 `text` 设为向量化列，把来源可区分的 `chunk_id` 设为 identifier 列，其他核心来源字段不参与 embedding。这一配置须在测试库实际验证。
5. [Knowledge 检索输出](/home/zj/aigc/langflow/src/lfx/src/lfx/components/files_and_knowledge/knowledge.py:1769)：输出正文列为 `content`；是否返回 metadata 由 `include_metadata` 控制。评测适配不能一律硬编码正文列为 text。
6. Knowledge 的 `metadata_json` 被写成统一 `source_metadata` 标签；不要把整批不同 chunk 的详细来源只放进一个统一标签。逐行来源用列保留，复杂映射留资产库并以 chunk_id 回查。
7. [原生 PGVector 组件](/home/zj/aigc/langflow/src/bundles/lfx-bundles/src/lfx_bundles/pgvector/pgvector.py)：使用 LangChain Community PGVector 的 `from_documents/from_existing_index`。不能假设它能自动识别任何自建 PG 表或自动执行 Knowledge 的注册/发布。

### 8.3 最小导入验收

先用独立测试 Knowledge 导入约 10–20 个经过审核的 chunk；本轮不执行。

- 选择正文、标题/页码、图注、表格、跨页段落，以及两个不同来源但正文相同的记录。
- 验证：每条记录的 chunk_id、document_id、source_revision_id、章节、页码、media_refs 可回读；复杂来源以 chunk_id 回查不丢失。
- 重复导入同一批数量不增加；不同来源的相同正文仍能分别定位；正文更新后旧版的处理明确。
- 明确 identifier 是否同时影响检索、删除和更新，而不是只观察首次导入成功。
- 抽查回答中的引用确实指向原 PDF/图表；确保后续 Parser/Prompt 不只保留正文而丢弃来源。
- 记录目标环境、Langflow 版本、模型/维度、Flow/Knowledge ID、输入导出和实际返回。

优先保留现有“团队库/个人库”的业务边界，用 document_id/subject_tags 区分教材；不按十本教材建十套数据库。是否按领域拆 Knowledge，沿用现有教师业务规划，并依据检索结果决定。

### 8.4 Chunk 策略建议

- 先按章节/段落、工艺步骤、图注和表格语义分组，再以约 500–1,000 中文字符作为初始实验范围，允许边界重叠；这只是待评估参数，不是固定最佳值。
- 不跨章节随意拼接；跨页连续段落允许合并，但保存每段来源与页 bbox。
- 工艺步骤尽量保留前置条件、动作、材料和限制；避免把“不能”“除外”等条件切走。
- 表格优先整表或带重复列头的行组；不能按固定字符截断 HTML。
- 图的首版检索文本来自原生图注和可靠关联段落，返回图片引用；没有描述的纯图保留可展示资产，不声称其视觉内容已可被文本向量召回。

## 9. Ragas 候选测试集与持续评测

### 9.1 用什么数据生成

输入应来自审核后的标准资产，而不是全部原始 Markdown。先以一个章节/主题作为生成单元，附 document_id、版本、section_id 和原始块引用；对长章节再拆成保留来源的证据组。

Ragas 官方示例提供 `TestsetGenerator`，可由 LangChain Document 生成候选题；内部支持文档节点、变换、关系和场景生成。这是出题中间表示，可保存为 JSON，并不要求项目部署图数据库。参见 [候选测试集生成](https://docs.ragas.io/en/latest/getstarted/rag_testset_generation/)。

生成后保留 generator 模型/提示词/配置和来源映射。若 Ragas 的默认变换重新切分输入，需把派生节点显式映射回资产 block/source span；不能默认生成结果自带可靠的标准 chunk_id。

### 9.2 生成题不等于金标准

建议第一批在《珐琅工艺》审核过的正文中生成约 30–50 个候选问题，经教师/领域审阅保留约 20–30 题。再补一小组实际表格用例，避免以无表格的 20 页样本覆盖全库能力。

题型包括：定义与术语、工艺步骤/限制、章节综合、跨段比较、同义改写、图注/表格查证。另由人工补充知识库无依据、缺条件需澄清和错误前提等负例；不能指望仅从正向教材生成完整的失败用例。

每条基准至少有：

```text
case_id / dataset_version / split / topic / question_type
user_input
reference / required_facts / expected_behavior
reference_block_ids / reference_source_spans / 可选 reference_contexts
asset_version / generator_config / review_status / reviewer / revision
```

- 按标准 block/span 标注证据，再映射各 chunk 策略；直接把当前 chunk_id 当唯一真值会妨碍比较新切分策略。
- 审核参考答案、事实与出处是否一致，尤其是工艺条件和数值；裁判分数不能修复 OCR 错误。
- 基准题不作为知识写回检索库，不把参考答案加进生成提示词。调优集与锁定回归集分开，跨题型/章节分层，避免近似改写跨集合造成虚高。

### 9.3 真实运行记录与 Ragas 输入

每次运行应保存：

```text
run_id / case_id / index_version / chunk_policy_version
Flow export hash / prompt version / LLM route / embedding profile
query / query rewrite（如有）
retrieved chunk_ids + ranks + scores + texts + source metadata
final contexts actually sent to the answering LLM
response / citations / trace_id / latency / token usage / errors
```

Ragas 常用数据字段是 `user_input`、`retrieved_contexts`、`response`、`reference`，具体依所选指标增补。参考 [Evaluation Sample](https://docs.ragas.io/en/latest/concepts/components/eval_sample/)。

**不能把 reference_contexts 复制为 retrieved_contexts。** 后者是当次真实检索。若有两路召回、去重和重排，分别保存各阶段列表；Faithfulness 应针对回答模型实际看到的上下文评估，不把被丢弃的候选也算成依据。

如果现有 Flow API 只给最终回答，需要在独立测试副本暴露检索输出或从可靠 Trace 取得该次证据。浏览器显示 Trace 成功不能替代数据导出。第一阶段直接评估文本 RAG 子 Flow，再接 Agent，避免工具选择错误和检索错误混在一起。

### 9.4 指标分层

| 层次 | 建议指标 | 边界 |
| --- | --- | --- |
| 资产 | 缺件/引用断链、页码与块映射覆盖、审核通过率、抽样 OCR/表格数值正确性 | Ragas 不能代替 PDF/图表人工核验 |
| 检索 | 按人工标注来源计算 Hit@K、Recall@K、MRR；Ragas Context Precision/Recall | 标准 ID 指标与 LLM 语义指标分别报告，不把二者混称 |
| 生成 | Faithfulness、Response Relevancy、可选 Factual Correctness | 忠于错误原文仍可能获得高忠实度，因此先治理资产 |
| 引用/业务 | 引用能否回查、引用是否支持该断言、资料不足时是否明确说明、条件/单位是否保留 | 需要规则和人工抽审，不能只看平均分 |
| 工程 | 失败率、延迟分位数、Token/成本、元数据完整性 | 异常、空输出、超时、裁判失败单独计数，不默默从分母删除 |

Ragas Context Recall 需要参考答案或参考上下文；LLM 版本使用参考答案断言作依据，和按标准来源 ID 计算的召回不是同一指标。参见 [Context Recall](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/context_recall/)。Faithfulness 检查回答相对于上下文的支撑关系，参见 [Faithfulness](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/faithfulness/)。其他指标范围见 [指标目录](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/)。

### 9.5 API 与运行方式

本次核对的当前指标文档使用 `ragas.metrics.collections`、`llm_factory` 以及 `score/ascore`，同时保留标记为 legacy 的 `SingleTurnSample + single_turn_ascore` 示例；生成教程仍展示 `ragas.testset.TestsetGenerator`。不要把搜索得到的不同年代代码拼成一个未经验证的脚本。

后续实施先选择并锁定 Ragas 版本，在独立评测环境验证生成与评分最小样例，再固定模型适配器和依赖。优先复用现有 OpenAI 兼容模型与嵌入服务，但需实测结构化输出、中文质量和重试行为；不假定“接口兼容”就能无条件跑通所有指标。评测环境不必打入每个学生运行容器。

本轮没有安装或执行 Ragas。后续如需 pip 安装，显式使用清华源 `https://pypi.tuna.tsinghua.edu.cn/simple`。

### 9.6 持续回归最小机制

1. 教材/纠错、chunk 策略、embedding、检索参数、重排、Prompt 或回答模型变更时触发回归。
2. 先跑少量固定冒烟题，再按影响范围跑审核基准；定期抽查真实学生失败问题，审核后补回归题。
3. 同一版本测试集对比基线与候选，保存逐题结果、按教材/题型分组结果、错误数、裁判配置和成本。
4. 锁定评测模型/提示词及可用版本，记录温度、重试和重复测量；无法锁定服务内部版本时说明这一限制。
5. 先建立基线再确定分数回退容忍度，不凭空承诺 0.9 等通过线。结构完整性、权限和关键来源丢失单独设硬门槛，不被平均分抵消。
6. 复用现有仓库脚本与 CI/人工命令触发，报告存 JSONL/CSV/Markdown；当前不需要新评测平台或新增定时任务。

## 10. 推荐行动与阶段交付

| 顺序 | 下一步 | 交付物/通过条件 |
| --- | --- | --- |
| 1 | 固定本轮 9 本资产清单，排除 09；登记金工实习 7 个表格内容缺口 | 9 本主文件齐全、缺口有位置；样本不混算；来源/版本可追踪 |
| 2 | 选《珐琅工艺》一个真实章节做标准化规范样例，补一本教材的真实表格样例 | 标准字段、章节树、页码映射、图文关系和 JSON Pointer 经人工核对；本轮设计不等于已完成该样例 |
| 3 | 以同一规范做本轮 9 份教材的批量规范化 | 每书质量报告、资产版本、异常清单；术语/关键数值优先审核 |
| 4 | 先在独立测试 Knowledge 做 10–20 chunk 验收 | 来源不丢、重复导入幂等、相同正文不同来源保留、更新/撤回明确 |
| 5 | 建立固定文本 RAG 基线 | 真实返回证据、可回查引用、固定模型/配置和逐题结果 |
| 6 | Ragas 候选出题、人审与版本化评测 | 候选与审核集分离、参考证据可靠、回归输入真实、结果可比较 |
| 7 | DSH/实训 Agent 接入同一 RAG 能力 | 工具调用和来源可追踪，不复制第二套知识库 |

这些步骤不要求等全库每页都审核完才能试验：先发布一个审核通过的章节建立最小闭环，再扩大资产范围；未审核部分保持待发布状态。

职责继续复用既有安排：AI 侧负责资产规范、内容质量、切分/检索效果与评测；后端负责正式身份/权限、教师共享发布和平台接口；教师或领域审阅人确认工艺术语、数值及参考答案。185 附件修复验收和张鹏全量需求对齐保持并行协调，不阻塞本地规范设计。

## 11. 本轮完成与未完成

已完成：本地 DSH 知识相关能力与 SDK 定位调查；9 份完整解析产物和裁剪样本的结构盘点；实际图表/公式/页码/版本差异分析；Langflow 入库与 metadata 源码核查；Ragas 当前官方入口核对；资产模型、处理阶段、接入与评测方案。

未完成：逐页内容审核、7 个缺内容表格的核验、可执行标准化适配器、标准资产正式发布、数据库写入/迁移、线上 Knowledge 验收、Ragas 出题/评分、DSH/deepagents 工具接入。09 已排除，不列补齐待办。所有数量来自本次文件读取，不表示 OCR/教材内容质量已验收。
