# Langflow 工作台账

最近更新：2026-12-30

已确定一次性迁入 Langflow 并同步重构台账。[迁移任务书及新台账起稿](docs/agents/deliverables/2026-12-30-单仓库迁移任务书.md)已整理，迁移待执行。

已交付 [Langflow 项目架构速览](docs/agents/deliverables/2026-12-29-Langflow架构速览.md)，含整体架构图和业务 API 调用时序图，覆盖模块职责、Flow 保存、画布调试和业务调用。

230 已创建四份单分支实训副本，原画布回读一致。四条链路均已实测返回结果。两份评审副本的视觉和反馈节点改用直连 deepseek-flash，默认配置图片复测通过。3D 引用占位编号已修正并复测。见[实测记录](docs/agents/deliverables/2026-12-29-230四份单分支实训.md)。

当日汇报见[2026-12-25 工作日报](docs/agents/deliverables/2026-12-25-工作日报.md)。

用户重建后启动及流水线测试正常。所贴日志显示健康 HTTP200，大写 PNG 任务 35c4496a… 成功，未出现 Git 模块导入错误；剩余主要为受限账号 MCP stdio 初始化403及 CORS 来源配置提醒。见[启动日志复核](docs/agents/deliverables/2026-12-25-230启动日志复核.md)，本轮未改远端。

Langflow docker_example/README.md 已补充本地 rsync 同步 Compose、Dockerfile 和两份 COPY 源码的命令，以及通过 SSH 在 230 构建、重建 Langflow、查看日志和健康检查的命令。本轮只更新文档。

后端启动截图 Git 扩展导入失败初查：230 上 PNG 修复前后两个镜像均缺 Python git 模块，修复后健康接口仍为 ok。截图报错为 lfx_bundles/git/gitextractor.py 的 ModuleNotFoundError，与附件后缀两行修复无关。185 是否最终启动或重启循环需后端提供后续日志和 Pod 状态；当前截图不足以判定进程启动失败。

用户希望先独立实现 RAG with Deep Agents，再研究与 Langflow 的结合；已按本地 Langflow c000be45b6 和 Deep Agents 033dd332 阅读源码及教程，形成[Knowledge 实现与独立实践说明](docs/agents/deliverables/2026-12-25-Langflow-Knowledge实现与Deep-Agents独立实践.md)。梳理创建/配置记录、文件与 Flow 两条入库路径、PGVector 表和余弦检索；线上镜像源码一致性与实际接口仍待核实。独立实践先作为独立实验，不预设直接读写 Langflow 内部表；用户此前要求暂缓加工教材、建库和入库，本轮未实施、未调模型或改业务代码。

用户已选择 LangChain Deep Agents 相关技术，首个场景仍为 2D 作品辅导；数据资产→知识库→Ragas 的顺序及暂不启动样例加工、建库、入库的要求保持。已阅读用户提供的 Deep Agents 本地教程、实施方案和 MinerU 图文子方案，形成[12月25日工作安排与路线梳理](docs/agents/deliverables/2026-12-25-今日工作安排与Deep-Agents路线梳理.md)。新方案提出独立 LangChain RAG、不依赖 Langflow，与此前复用 230 Knowledge 的方向存在待澄清的集成边界；选择 Agent 框架不自动决定检索入口。新方案的10本教材、批量生成图片描述和会话/服务能力均需按既有9本范围及实际验证对齐。今日优先收敛2D输入输出、资产来源字段和检索接入边界；185后端验收及需求对齐并行跟进。本轮未登录远端、运行模型或修改业务代码。

当日汇报见[2026-12-24 工作日报](docs/agents/deliverables/2026-12-24-工作日报.md)。此前范围确认：首个 Agent 业务场景仅考虑 2D 作品辅导；教材图片保留来源关联、检索图注/正文并按需调用视觉模型。用户要求继续梳理，暂不启动样例加工、建库或入库。Agent 技术现已选定 Deep Agents。

本次用户将下一阶段主线明确为“先做好数据资产，再建设知识库，最后用 Ragas 建立持续评测”。已完成并补充[DSH、MinerU 知识资产与 Ragas 评测方案](docs/agents/deliverables/2026-12-24-DSH与MinerU知识资产及Ragas评测方案.md)，前置决策版。按用户要求排除 09，本轮 9 本合计 1498 页、21024 内容块、6918 图片块、107 表格块；9 本的 7 类主文件均非空、JSON 可解析，但《金工实习》有 7 个 table 正文及图片路径为空，已记具体页码待核验。用户明确复用 230 Create Knowledge Base 入口和现有 PostgreSQL 后端。230 版本只读实查为 1.14.1，管理自动登录返回403，未创建库；本地对应源码显示 Knowledge PG 后端为余弦向量检索，无 Hybrid 分支，上传路径不自动识别教材图片或解析 MinerU JSON schema。已查用户指定 MinerU API、Skill/MCP 文档及 pdf-parser-test；MCP 协议可衔接，托管端鉴权和本地路径可达性待实测，未安装 Skill。补查本地 deepagents 033dd332eca0（SDK 0.7.25），建议列为后续 Python Agent 试验候选，不替代资产/Knowledge，未做性能比较。首版资产采用 JSONL+媒体清单，下一步先定章节/图表规范样例再验收 Knowledge 元数据与去重，最后 Ragas；DSH/deepagents 接入后移。仅调研和文档，未修改业务代码、未加工入库或运行模型评测。后端 185 验收与需求对齐仍待反馈。

用户确认已把 tar 构建包交给后端，交付完成；后端构建、185 部署和实测结果待反馈。project/v1.14.1 已提交修复及部署配置，构建上下文和源码引用对齐；后补的打包文档及部署协作规则已提交 c000be45b6。此前交付的归档不含新打包章节，后续重新打包即可带入。此前安排围绕实训 Agent 开展 Harness 实践；当前按用户最新说明，先推进上述数据资产、知识库和评测主线，Agent 接入后移。

已从 project/v1.14.1 生成后端最小构建包 /home/zj/aigc/langflow/dist/langflow-pngfix-20261224.tar.gz，包含 Dockerfile、Compose、README 及 COPY 所需的两份源码，使用 git archive 排除本地环境凭据。后端解压后以包根目录为构建上下文。

Langflow 主工作树已切到 `project/v1.14.1`，基于官方 v1.14.1 加附件修复 956c345847，再迁入部署配置和原有示例，提交 c0c70e5380。核对旧 main 的4个项目提交未改平台核心源码。旧 main 保留，未提交部署内容归档于 `archive/main-before-v1.14.1-20261224`（1067cab744）。新 Compose 以仓库根目录构建，直接 COPY 真实 src，已做 YAML 和差异检查，本轮未重建线上镜像。

已补齐 230 部署文件到本地 Langflow 主工作树的同步：Dockerfile、Compose 及 COPY 所需的两个模块内容与远端一致，补丁模块另与源码修复提交 956c345847 比对一致。README 已更新可复建说明，源码修复分支保留。

已按用户确认扩充 workflow 的 AGENTS.md，明确源码在 langflow 项目修改、跨仓库先读适用规则及分环境验收。新增 langflow/docker_example/AGENTS.md，覆盖开发部署、构建、Harbor 发布和后端镜像交付。langflow 根目录 AGENTS.md 保持原文。

已形成[今日工作与双仓库协作建议](docs/agents/deliverables/2026-12-24-今日工作与双仓库协作建议.md)，优先附件修复的后端验收、源码与部署入口对齐，再推进实训 Agent 最小链路。

已将本地 Langflow 的 `docker_example/README.md` 翻译为中文，并根据 230 实际运行容器更新部署路径、镜像、PGVector、环境配置与运维命令，包含 Harbor 固定镜像引用。

Langflow 1.14.1 附件后缀修复已提交（`956c345847`），通过 230 两种后缀的 Playground 回归及 PGVector 检索回归。镜像已推送 Harbor `edu/langflow:1.14.1-pgvector-pngfix-20261224`，digest 为 `sha256:f735526c51460340a7a2ca2c6b9943955cb32dd89c0fa3ab7ecc15a76fc7d0f0`。见[后端交付单](docs/agents/deliverables/2026-12-24-Langflow附件修复后端交付.md)，185 测试 Pod 拉取和验收待后端执行。

当日汇报见[2026-12-23 工作日报](docs/agents/deliverables/2026-12-23-工作日报.md)。

230 Image Sentiment Analysis（0b46d17e…）附件故障：Trace d76b344c… 上传大写 .PNG 成功且原文件可解码，随后 ChatOutputResponse 报 File type is required，未进入模型。用户确认同一图片改名为 .png 后通过。230 通过 HTTPS 已认证读取 Harbor edu 项目。12 月 24 日再修复、验收和交付，见[附件后缀修复与镜像交付计划](docs/agents/deliverables/2026-12-23-附件后缀修复与镜像交付计划.md)。

Image Sentiment Analysis 本地 Starter 模板的说明便签、系统提示词和顶层 description 已翻译为中文；保留情感输出的英文标签，并移除便签的模板翻译键以避免覆盖。JSON 解析通过，目标环境尚未验收。

230 的 Sequential Tasks Agents（33ed77e3…）便签已改为中文，说明配置、三个 Agent 的分工和 Playground 运行方式。移除该便签的模板翻译键，保存回读和翻译接口复查均通过，其他节点和连线保持原样。

用户确认通过画布 Read File 选中 full.md 并运行入库节点的 PGVector 报错已修复。Playground 附件属于 Chat Input 消息，当前画布没有将附件传入文件读取和入库分支。

230 升级后的模型下拉问题，用户已通过设置 `LANGFLOW_PROVIDER_CREDENTIAL_ALLOWED_HOSTS=api.siliconflow\.cn` 确认修复。先前检查已确认环境变量仍存在。

230 升级后只读复核：运行容器中 `OPENAI_BASE_URL`、`OPENAI_API_KEY` 及两项 `OPENAI_COMPATIBLE_*` 均非空，`langflow` 管理账号的 Global Variables 也有四项。当前导入名单含两项 `OPENAI_*`，不含两项 `OPENAI_COMPATIBLE_*`。用户实际看到缺失的账号、页面或容器待确认。

230 已用主 Dockerfile 和 docker-compose.yml 构建并启动 Langflow 1.14.1 PGVector 镜像。应用库已备份至 230 的 /tmp/langflow-compose-build.Ex7Y7R，PostgreSQL 容器未重建。健康检查通过，浏览器 Playground 再次命中 TEST-4cdce5a0c9。

230 的 PGVector 镜像构建定义已保存到本地 Langflow 仓库 `docker_example/Dockerfile.pgvector-flow`，对应线上镜像 `langflow-native-kb:1.13.5-pgvector-flow`。

230 已建 [PGVector RAG 独立测试 Flow](docs/agents/deliverables/2026-12-23-PGVector-RAG改造验收.md)。Langflow 1.13.5 已补官方 PGVector 组件，使用独立 Collection 和 SiliconFlow BAAI/bge-m3。SQL 验证存储为 1024 维，真实浏览器 Playground 搜到样本文档编号。重复构建产生两条测试向量，尚未做去重。

**下次前端联调时提醒周净反馈：模板便签保存后重开显示旧文案（待反馈）。** 在 230 打开 Hybrid Search RAG 模板派生的 Flow `7380c807-cb97-4dc2-b5a8-79e64174c8ca`，编辑左侧便签、保存并重新打开画布。数据库已存中文，前端仍按 `i18n_key` 加载模板翻译并覆盖显示。预期用户编辑后优先显示已保存正文。临时方案是新建普通便签并复制正文。

230 Hybrid Search RAG 便签回退复查：北京时间 15:14:30 的数据库记录中，左侧便签 note-txfLt 已保存中文，仍带模板翻译键 template_notes.hybrid_search_rag.f8268601。源码显示 note_translations 按键返回模板文案，前端会覆盖画布中的便签正文，与重开后出现英文模板文字吻合。建议在现有画布新建普通便签并复制正文，以避开模板翻译键。未修改在线 Flow。

230 的 `zj-test-rag-with-hybrid-search`（7380c807…）保存问题初查：数据库现有 13 节点、7 连线，最后更新为北京时间 12 月 23 日 15:05:12。容器日志未找到可对应的保存 PATCH；近期模型凭据相关日志属于执行或组件构建错误，尚无证据关联保存问题。待从用户画布捕获一次保存 PATCH 的状态和响应，或确认请求未发出。本次只读。

用更新后的测试登录态只读核对 185 Web Search Trace。此次 Agent 实际调用 URL 工具的 fetch_content 读取 wttr.in，Web Search 仅注册为工具。结论已补入[核查记录](docs/agents/deliverables/2026-12-23-双库重排与Agent工具核查.md)。

已完成[双库重排与 Agent 工具核查](docs/agents/deliverables/2026-12-23-双库重排与Agent工具核查.md)。确认 Hybrid Search RAG 可参考 Astra 的单库混合检索，双库仍需验证合并后的统一重排。Web Search 源码确认默认走 DuckDuckGo HTML，指定 185 Trace 与 Flow 未登录返回 401，实际工具调用待查。

已完成[实训 Agent Starter 与子 Flow 核查](docs/agents/deliverables/2026-12-22-实训Agent参考核查.md)。本地可参考 Simple Agent，以 Run Flow 的 Tool Mode 接入双库问答。同项目工具调用在 185 待实测。

GitHub 首次推送准备：已将待提交文档中的 MinerU Token、学生账号密码及平台 Token 替换为占位符；已有 8 个提交的常见密钥格式扫描未命中（不代表完整凭据审计）。用户修改后复查远端为 Private，已获授权推送至 origin/main。见[准备记录](docs/agents/deliverables/2026-12-22-GitHub首次推送准备.md)。

当日汇报见[2026-12-22 工作日报](docs/agents/deliverables/2026-12-22-工作日报.md)。

## 12月22日最新任务状态

- 230 上的 Langflow 测试工作流用于了解运行机制。230 的 PostgreSQL 是 185 所有 Langflow 实例共用的数据库服务，容量与复测以 185 场景为准。
- 教师共享与学生隔离已由用户实测确认通过，以用户覆盖的范围为准。下方两学生只读记录保留为早期证据。
- K8s 模型变量的注入来源已与后端确认。前端退出问题、故障时 worker 的 FD 峰值及原因仍需核对。
- PostgreSQL 连接槽耗尽及 worker Errno 24 已整理为[稳定性汇报稿](docs/agents/deliverables/2026-12-22-Langflow稳定性问题汇报.md)。数据库上限实测为 2000，185 原报错工作流和课堂并发待复测。
- 张鹏需求对齐尚未完成，用户已联系两次，等待产品侧给出对齐时间及阻塞信息。双库端到端已跑通，待评估检索是否召回对应证据、回答是否基于证据及引用是否准确。PDF 人工质量对比及最终选型待完成。

230 已合并主 Compose 和 override，并通过 env_file 读取同目录 .env，解决 OpenAI 变量未注入容器的问题。部署前验证 PostgreSQL 服务配置哈希一致，只重建 Langflow。运行容器确认两个 OpenAI 变量存在，健康接口返回 ok。已有账号的 Credential 及模型问答待复测。见[部署记录](docs/agents/deliverables/2026-12-22-230%20Compose配置合并.md)与[默认配置说明](docs/agents/deliverables/2026-12-22-模型默认配置与后端联调确认.md)。

已整理本次双知识库参考查找、吴浩在线Flow检查与授权修改、两轮问答实测、API/密钥/平台Token区别及待验收项，形成可供其他对话引用的[对话交接文档](docs/agents/deliverables/2026-12-22-双知识库Flow与认证对话交接.md)，不含凭据。

用户补充后端已配置 OPENAI_BASE_URL/OPENAI_API_KEY，并报告前端无法退出及 Langflow accept 的 Errno 24。已核对 230 Compose 的 env_file 与源码导入规则，整理[默认配置及后端确认项](docs/agents/deliverables/2026-12-22-模型默认配置与后端联调确认.md)。用户已确认 K8s 注入来源，退出流程和故障时 FD 峰值待核实。

用户授权后已通过Flow API修改吴浩双库Flow：两路Parser改Stringify保留现有元数据、B改称个人知识库并补引用约束、移除未连线组件；提交前并发比较及保存后回读通过。仅带平台Cookie执行HTTP200，回答带两库文件名及片段标识；确认本链路无需额外API Key，页码引用尚待人工核验。见[修改与复测记录](docs/agents/deliverables/2026-12-22-吴浩双知识库Flow检查与APIKey说明.md#用户授权修改与平台-cookie-单独执行复测)。

已只读检查吴浩手改双知识库 Flow b47c9435…，双路 Retrieve→Parser→Prompt 连线完整；一次短问答HTTP200、中文回答分别使用A/B内容，未修改Flow。Parser仅保留正文，文件/页码级引用待补；未连线DeepSeek组件不参与运行。185网关仅带Langflow API Key读Flow返回401缺少access_token，平台Cookie可读；两者同时携带执行成功。补充登录文档确认平台Cookie兑换流程。见[检查与API Key说明](docs/agents/deliverables/2026-12-22-吴浩双知识库Flow检查与APIKey说明.md)。

已核查本地 Langflow `cc1c35cbe1` 的 Starter Projects、随附 JSON 和相关组件：未找到同一 Flow 检索两个独立知识库的完整模板；可复用 Vector Store RAG 扩成两个 Knowledge 检索支路，分别经 Parser 进入 Prompt，或通过原生 DataFrame Operations 的 Concatenate 拼接。Hybrid Search RAG 的两个 AstraDB 分别用于入库和检索，不能作为双库融合证据。仅静态核查，目标环境双库验收待做。见[参考核查](docs/agents/deliverables/2026-12-22-Flow调用两个知识库参考核查.md)。

最新只读复核：230 PostgreSQL 的 SHOW max_connections 返回 2000，Langflow 健康接口返回 ok。连接上限已生效，原报错 Flow 和课堂并发仍待复测。

已将 max_connections=200 同步至 230 的 docker_example/docker-compose.override.yml。Compose 合并校验通过，仅重建 postgres，容器已启动且 SHOW max_connections 返回 200。Langflow 容器保持运行，原学生 Flow 待复测。

已将 230 的 docker_example 当前 Compose 和 Dockerfile 共 5 份同步到本地 Langflow 的 docker_example，并逐份比对内容。主 Compose 更新，override 新增，另外三份内容一致。远端历史备份和含凭据的环境文件未同步。

230 PostgreSQL 实查 max_connections=100、超级用户保留3，采样客户端会话52。日志有335条连接槽不足报错，确认指定 Trace 的异常来自建连阶段。已整理[配置建议、验收及回退](docs/agents/deliverables/2026-12-22-230%20PostgreSQL连接槽排查.md)，尚未重启共享库。

指定 Trace `0588bb5c-5590-481f-bcae-99f30c228443` 排查：两个学生首次查询 Trace/Flow 超时；复查学生1均404（Trace not found），学生2仍超时。待从运行该 Flow 的登录态取失败节点和原始异常。源码显示 Knowledge 详情按内部名称路由，列表展示名可将下划线替换为空格；前次按 ID 和展示名所得404不能作为数据库权限证据。

## 12月22日后端两学生账号联调

后端提供的两个学生身份均兑换成功，访问各自 Langflow；whoami 的用户 ID 不同，但均为超级用户。各有一条同名、不同 ID 的默认 Flow，互读对方 Flow ID 均404；两人知识库列表均有同名同 ID 的 `t28 teacherbk`，按 ID 和名称访问详情均404，检索、来源和只读未验证。首次兑换后访问版本接口两次超时，重试正常，原因未确认。教师身份、共享入口及容器/数据库映射待后端提供；未修改远端。见[联调记录](docs/agents/deliverables/2026-12-22-后端两学生账号联调核对.md)。

## 12月22日工作安排

已结合12月21日leader安排、当前台账及后端新登录说明整理[今日工作安排](docs/agents/deliverables/2026-12-22-今日工作安排.md)：优先张鹏全量需求对齐、后端身份与共享隔离联调、并发和扩容估算；其次推进PDF同样本质量评估及知识库评估数据。后端已提供两名学生的登录方式，教师测试身份、共享入口与三方映射待确认；尚未据此完成三账号验收。计划未执行登录或远端修改。

## 12月22日 PDF 接口反馈

MinerU CDN TLS 故障已进一步定位：当前进程仍有代理环境变量，经代理下载失败；临时移除 HTTP_PROXY/HTTPS_PROXY/ALL_PROXY 大小写后，本机使用 `test_mineru_precision.py --batch-id` 成功下载并解压已有精准批次，无需重新上传或使用 231。不能仅凭现象确认代理与 VPN 的具体关系，未修改用户系统代理配置。[实测记录及命令](docs/agents/deliverables/2026-12-22-MinerU解析测试.md)。

MinerU 测试输入始终为本地 20 页 sample.pdf 并直接上传，231 只曾用于下载结果。用户要求本地方式后重新验证：本机查询已有精准任务为 done，但直接访问结果 CDN 仍遇 TLS EOF，未能下载；本次未使用 231，既有结果文件仍在本地。详见[记录](docs/agents/deliverables/2026-12-22-MinerU解析测试.md)。

MinerU 精准测试脚本现自动读取 `pdf-parser-test/.env` 的 `MINERU_TOKEN`，查询已有批次并取回结果成功，无需交互；`.env` 已由 Git 忽略。依据用户指定本地 MinerU 文档，精准模式上传前保守检查 200 MB/200 页，轻量模式 10 MB/20 页；用超限样本验证拦截。精准模式返回 ZIP 并解压，轻量模式返回 Markdown。详见[测试记录](docs/agents/deliverables/2026-12-22-MinerU解析测试.md)。

已完成 [MinerU 测试脚本与使用说明](pdf-parser-test/README.md)：Agent 轻量模式免 Token，精准 VLM 模式使用运行时 Token，本地 PDF 经签名上传。相同 20 页样本两模式完成：轻量 Markdown 13974 字符；精准 Markdown 16876 字符、41 个图片链接均存在，完整 ZIP 已保存。当前机器访问结果 CDN TLS 失败，已通过 231 下载；Token 未保存，识别准确率及版面质量待人工评估。见[实测记录](docs/agents/deliverables/2026-12-22-MinerU解析测试.md)。

用户在 231 本机复测 12018 直接传 20 页 PDF：文件服务本机 HEAD 返回 200，任务 `qrec_20261222094118_d6423f61` 提交成功但最终状态 4、全部处理失败，`data` 为 null。服务是否下载文件及具体失败原因尚未核实；接口文档描述图片 URL。已整理可转发给陈娜的[失败反馈报告](docs/agents/deliverables/2026-12-22-12018接口直接传PDF测试反馈.md)，未发送。

## PDF 图片识别测试（2026-12-21）

按作业批改接口文档准备[测试脚本及说明](pdf-parser-test/README.md)：文档无 PDF 直接转换接口，使用 12017 手写答案识别的图片 URL 输入和 fullText 输出，按页组装 Markdown，不代表原版式还原。指定 150 页 PDF 已截取前 20 页，任务 `slv_20261221185841_x1cd880e5` 完成，返回 20 页、216 行、20 页非空，生成 Markdown；识别准确率与版式尚未人工验收。实测过程与限制见[交付记录](docs/agents/deliverables/2026-12-21-PDF图片识别测试.md)。

追加实测：将 20 页 PDF 地址直接传入 12017，任务 `slv_20261221190324_x76b628ba` 下载 PDF 成功但资源返回图像读取错误、0 行；总状态仍为完成。脚本已增加资源级错误检查，不能仅凭任务状态判断识别成功。

核对陈娜提供的 12018 在线接口：`data.fullText` 汇总图片文字，`imageResults` 包含每图文字、行和图形；直接传同一 PDF 实测任务 `qrec_20261221194723_847566a8` 状态 4 全部失败，传首页 JPEG 任务 `qrec_20261221194719_fe2a8426` 成功返回 9 行、1422 字符。现有测试脚本仍调用 12017，不能当作 12018 客户端；详见[记录](docs/agents/deliverables/2026-12-21-PDF图片识别测试.md)。

按用户要求已用 12018 对 20 页图片完成任务 `qrec_20261221200737_90850f7b`：20 页均有文字，共 216 行、16682 字符，返回 70 个图形且 Markdown 图片链接均存在。新增 [12018 脚本](pdf-parser-test/test_12018_markdown.py)及[Markdown 输出](pdf-parser-test/output/markdown-test/12018/qrec_20261221200737_90850f7b/result.md)；原版面及识别准确率未人工核验。

## 12月21日 Leader 一对一会议关键决策

会议主题：Langflow 需求对齐与 PDF 解析选型评估。参会人：周净（一对一）。

1. **🔴 P0 立即与张鹏完整需求对齐**：leader 明确反对点状沟通，指出当前对接存在需求遗漏风险。要求对产品构思、落地细节、功能边界做全量对齐，锻炼结构化/流程化思维。可借张鹏产品视角推动跨部门落地。
2. **PDF 解析选型需实证**：当前本地规则兜底，备选 Manner / 百度 OCR。原则：优先团队共用一套；独立选型必须有 Case 测试数据和合理论据；不同场景（手写 vs 印刷排版）可按业务划分保留多套，但需实证。
3. **性能与并发必须提前规划**：预估多大学多班级同时使用场景负载，明确动态扩容机制和服务增加判断标准。
4. **团队协作边界确认**：复生独立完成 Langflow 部署（leader 只给代码指导不代劳）；邢伟/李坤从传统测试转向 AI 数据驱动测试思维。
5. **暂停新任务**：集中精力夯实 Langflow 当前项目基础。
6. **K8s 基础设施就绪**：鹏飞搭建完成，科科测试通过；教师知识库 + 容器隔离测试已完成。
7. **Dataset + Evaluation 评估体系启动**：正在收集知识库数据提升 RAG 准确率，需量化成果。
8. **平台比赛模块替换**：Langflow 工作流落地后替换现有比赛模块，当前做准备。

会议记录：/home/zj/daily_work_note/work_plan_by_leader/20261251会议记录.md · 梳理文档：/home/zj/daily_work_note/work_plan_by_leader/20261221-leader工作安排梳理.md

## 教师知识库质量推进

补充PDF核查：17863实际extract_text_from_bytes函数使用pypdf逐页extract_text，无OCR；Knowledge上传路径本地源码调用此函数。扫描PDF需另行OCR/配置Read File高级解析，后者依赖未验收，容器提示无PyTorch。结果已补入入门安排，未改环境。

17863版本接口最新实测为1.14.1（覆盖旧版本记录，未查升级来源）；本地源码4c90985abe尚无Datasets/Evaluations页面路由。结合官方文档已整理[Knowledge、Datasets与Evaluations入门安排](docs/agents/deliverables/2026-12-21-教师知识库与Datasets评估入门安排.md)：先分两领域盘点资料和抽取片段，准备每库5题，固定单库问答基线再评估对比。17863为学生试验环境，不充当正式教师发布源；未改远端、未启动评估，线上评分项待实测。共享隔离继续等待后端三账号。

## 当前优先：后端三账号共享与隔离联调

最新只读实测：用户新提供的langflow_token Cookie访问185网关成功，存储状态、whoami、知识库列表及指定Flow均可读取；同Token作为Bearer返回401。当前原生身份langflow为超级用户，不能据此验收普通学生隔离。知识库teacherbk为Postgres、24片段、bge-large-zh-v1.5；指定Vector Store RAG为7节点6边。尚未验证共享来源、检索、只读或跨学生隔离；未改资源、未保存Token。

已使用用户提供Token只读请求网关whoami，返回401“access_token无效或已过期”；Token自带未验证exp对应北京时间2026-12-19 00:35:23，早于当前日期12月21日。未读取受保护Flow/知识库、未修改数据，未持久保存Token。等待当前有效平台登录态，页面截图中的知识库可见不能替代API共享/隔离验收。

后端拟提供1老师/2学生，用户确认共享范围为老师主动共享的Knowledge和Workflow模板。K8s共用PG实例，账号及数据库/schema隔离层级待核实。已探测185:30034页面和/lf API，均401缺少access_token，尚不能读受保护Flow；不使用旧230 Key代替平台身份。已准备[三账号联调安排](docs/agents/deliverables/2026-12-21-后端三账号知识库与模板共享隔离联调安排.md)及4份虚构样本：先确认身份/映射，再验共享检索/只读/未共享不可见、个人写入与隔离、模板独立副本及执行，最后更新/撤销/融合/恢复。等待后端正常登录方式与三账号，未改其资源或上传样本。

## 12月21日模型配置调查

已修复用户Agent测试Flow fae4502a…的一处明确配置错误：DeepSeek Key/模型已填但OpenAI API Base为空，补为https://api.deepseek.com后，保持Agent/连线，完整Flow单次短问答HTTP200且有非空中文输出。原Trace取消触发方未完全确认，浏览器流式路径待用户复测。未重启或改Key，见[修复与验证](docs/agents/deliverables/2026-12-21-Agent无输出Trace排查.md)。

已排查用户指定f9aa6aa1…：Trace虽ok，但Agent及最终输出为None；日志确认约65.8秒后Build cancelled、任务被system取消。无模型不存在/Key无效等明确异常，取消触发方未确认。另有Message缺text/sender警告但未证明因果。未修改或重跑，见[Agent取消排查](docs/agents/deliverables/2026-12-21-Agent无输出Trace排查.md)。

用户拟将DeepSeek文本LLM与硅基OpenAI Compatible嵌入分开。源码支持通过官方OpenAI兼容模型组件显式指定DeepSeek端点/秘密Key，嵌入仍选硅基bge-m3；通用模型选择器依赖供应商配置，仅写DEEPSEEK环境变量不自动切换。已记录[配置路径及Base URL凭据类型注意点](docs/agents/deliverables/2026-12-21-DeepSeek文本与硅基嵌入分离配置调查.md)，未改部署或实际调用。

## 12月18日后端口头对接更新

继续核查SQL Credential兼容性：临时对象验证普通字符串通过、Credential被现有MessageTextInput拒绝、单独改为SecretStrInput后校验通过。属于当前SQL连接字段定义与秘密变量保护不匹配，不是数据库不支持，也不能说只有Knowledge才能连。若保留SQL可做单字段组件补丁；Knowledge是用户已选的另一条正式方案。尚未部署补丁/迁移，见[调查证据](docs/agents/deliverables/2026-12-18-SQL数据库组件Credential兼容性调查.md)。

新失败3dde760c…已定位：READONLY_DATABASE_URL自动导入为Credential，但原生SQLComponent.database_url是普通MessageTextInput，校验拒绝注入。先前变量保存/驱动查询通过不代表SQL执行通过，已更正文档；不将含密码DSN改Generic绕过限制。按用户官方Knowledge方向，改由后端PGVECTOR连接读取并迁移检索节点，当前执行失败尚未修复。[错误证据](docs/agents/deliverables/2026-12-18-学生Trace报错排查.md)。本轮未改变量/配置、未重跑模型。

用户报错Trace排查：提供的c1063b50…实际成功（输入1走Else）。相邻失败f3d729e1…的Trace与日志确认OpenAI SDK chat/embeddings模块导入锁死锁，不是PG死锁或DSN必填问题；疑似模型组件并发懒加载竞争，尚未实施修复。另一失败91848ecc…原因未确认，见[排查记录](docs/agents/deliverables/2026-12-18-学生Trace报错排查.md)。本轮未重跑模型或修改部署。

用户授权后已同步230学生001的Compose和.env并重启17863：健康/登录通过，四变量与模型配置自动导入成功；写区暂为public，教师区teacher_rag，只读DSN沿用旧连接，教师表241条且不可写。0429e7d5…三个SQL节点已恢复为READONLY_DATABASE_URL引用，57节点68边；未改授权、重建镜像或运行模型。见[同步与验收](docs/agents/deliverables/2026-12-18-230四变量同步与重启验收.md)。Knowledge迁移仍未完成。

用户指定四变量LANGFLOW_DATABASE_URL/LANGFLOW_RAG_SCHEMA及READONLY_DATABASE_URL/READONLY_RAG_SCHEMA，旧ENAMEL_READONLY_DSN后续更名。已查到官方STORE_ENVIRONMENT_VARIABLES与VARIABLES_TO_GET_FROM_ENVIRONMENT导入机制，更新本地新Compose/.env.example及SQL版导出引用，未改远端；组件仍需模板绑定，schema/权限不因命名自动生效。官方Knowledge当前仅一组部署级Postgres连接，双DSN/schema不能仅靠四变量自动实现，见[机制与边界](docs/agents/deliverables/2026-12-18-容器环境变量自动导入与读写知识库配置.md)。

用户决定自行构建/启动。已新增[Knowledge最小镜像目录](student-runtime/native-knowledge/README.md)，含官方基础+pgvector Dockerfile、独立compose.yml、忽略文件及同步/构建/启动/回退命令。保持001现有DSN/密钥/外部卷，未操作远端；本地YAML与静态检查通过，Docker/Compose实际校验及构建待用户在230执行。[交付记录](docs/agents/deliverables/2026-12-18-Knowledge最小镜像构建交付.md)。

最新知识库方向：用户选官方Knowledge体系，并明确旧知识库无须保留。重新核查Components文档与后端源码：官方支持PostgreSQL，17863已有PG驱动且SQL查询通过，缺的是Knowledge Postgres后端的可选Python pgvector包，不能称官方无PG依赖。补依赖镜像切换命令未获执行，本轮未动远端/删除数据；576705cc业务迁移尚未完成。见[依赖复核](docs/agents/deliverables/2026-12-18-官方Knowledge与PostgreSQL依赖复核.md)。

只读核对另一个备份576705cc…：48节点39边（18个note），含5个自定义EnamelPGVector，无EnamelDesignBranch。本轮替换的6个业务节点来自0429e7d5…原图，不来自该备份；备份未修改/执行。

已按用户授权原位改造17863五意图0429e7d5…：替换6个自定义业务节点，现57个原生节点68条边，保留官方镜像且未安装包。原生嵌入+Parser固定SQL+SQL Database实现现有学生pgvector副本召回，仅放行230数据库主机；问答、提示词、2D有图/无图、3D缺数据及Else样例通过，浏览器保存PATCH200/刷新保留全部连线。创意截断已修复，完整输出三个方向，但观察到工艺混用，已补提示词禁则，针对性复验未再建议高温烧制；教学质量仍待复核。见[原生业务交付](docs/agents/deliverables/2026-12-18-五意图业务Flow原生展开交付.md)。不等于原生Knowledge多库同步或个人融合完成，教学质量与目标后端镜像仍需验收。

重新只读核对旧五意图0429e7d5…：14节点19边，输入/路由/6个输出为原生，另外6个EnamelDesignBranch为自定义且不在17863当前组件目录中。不能把“Smart Router原生”理解为完整业务Flow全原生。未执行或修改旧图。

最新方向：用户确认原生组件优先、必要时允许自定义。已按明确授权将17863切为固定摘要langflowai/langflow 1.13.5，保留001数据库/卷/原4条Flow，未安装包或打包本地代码。新建原生Smart Router示例c3b286c1…，一次creative_guidance分类HTTP200；镜像无Enamel组件且无pgvector包，旧业务Flow未删除、不保证能执行。完整五意图原生替换与最小依赖仍待推进，见[切换实测与逐路安排](docs/agents/deliverables/2026-12-18-17863官方镜像验证与原生五意图改造安排.md)。002/003及教师实例未切换。

已实查230学生PG镜像：两个自定义组件及三个Flow与本地/远端构建目录哈希一致，代码确已打包；启动脚本仍固定7860，尚未含本地可配置端口更新，初始化脚本未打包。原生Knowledge为另一路镜像/交付，不混入学生PG验收。见[镜像代码核查](docs/agents/deliverables/2026-12-18-230学生镜像代码打包核查.md)。未重建或修改远端。

用户反馈后端当前索取workflow和模型Key等，ZJ聚焦提供workflow。按leader分工，调整为AI侧交可执行Flow、依赖/配置说明和效果证据，平台实例/凭据注入及网关接入由后端接入；不将此理解为RAG/VLM/指标融合等AI职责已移交。现有JSON还依赖受控组件、学生知识库副本及DSN，不能记成只填两项Key即可运行。详见[交付边界梳理](docs/agents/deliverables/2026-12-18-后端口头对接后的交付边界梳理.md)。平台端到端联调仍待完成。

当日汇报：[2026-12-17工作日报](docs/agents/deliverables/2026-12-17-工作日报.md)，按用户提供的编号条目格式整理，区分已验收成果与待联调事项。

## 当前目标

ZJ（周净）即项目负责人本人。任务安排依据[12 月 14 日修订会议记录](/home/zj/daily_work_note/20261214会议记录.md)。

按 12 月 14 日会议，优先完成场景化入口与真实教学验收，目标在元旦前达到可上线程度。现有五意图和三份 JSON 作为可复用基础。ZJ 负责项目任务拆解、推动ZP需求梳理、确定用户隔离方案与整理测试数据。方案结合学校/学生隔离、30–50 人课堂负载和成本评估。你负责 AI 模板与效果，后端负责平台身份、生命周期和路由实现，具体研发对接人待落实。[会议后工作安排](docs/agents/deliverables/2026-12-14-会议后工作安排.md)

## 已确认的部署与数据方案（2026-12-16）

用户决定全部实例使用外部 PostgreSQL，复用230原Demo的数据库服务；一生一容器、一数据库账号、一独立库。用户再次确认：学生运行时只读取自己独立库中的教师知识库副本，原Demo教材表仅作为同步源；教师RAG按版本由项目后端事件触发复制到学生库，教师区只读，禁止用Codex手动复制作为运行流程。账号/库命名、权限和同步流程见[设计](docs/agents/deliverables/2026-12-16-学生独立PostgreSQL与知识库同步设计.md)。本地模板已取消SQLite默认并增加DSN检查，旧17861/17862用户确认不迁移，新001/002环境已部署，生产自动开通与同步由后端实现；已提供人工[数据库开通/同步测试脚本及分工](docs/agents/deliverables/2026-12-16-学生数据库测试脚本与后端分工.md)，用户已用luckyzj执行建库、首次同步与verify，001/002各241条且只读检查通过；脚本支持--env-file读取本机Demo配置并生成连接。

## 运行时交付约定补充

已准备可直接转发的[后端网关与运行参数交接](docs/agents/deliverables/2026-12-17-后端网关对接与运行参数交接.md)及[运维镜像与K8s交接](docs/agents/deliverables/2026-12-17-运维镜像与K8s交接.md)，含003验收基线、源码差异、开通顺序、运行参数/调用契约、职责与待回复确认单。文档完成，尚未对外发送或获得双方确认，未修改网关。

已按用户要求将已核实的185/186/187集群配置、连接命令、网关/存储状态和待确认项写入[服务器配置](/home/zj/daily_work_note/server-configs/k8s-cluster-185.md)，不含密码、令牌或私钥。

2026-12-17用户确认已将230构建目录交给运维；K8s三节点Ready，已有网关。随后已用230验收镜像在186部署独立学生003：入口185:30863，外部student_db_003、241条只读教师副本、独立2Gi PVC、普通账号与三个Flow初始化通过；单次五意图问答及同节点Pod重建后的Flow/两条聊天/PVC标记恢复通过。[部署与恢复验收](docs/agents/deliverables/2026-12-17-K8s学生003部署与恢复验收.md)。现有1.14-pgv归档与230运行时配置不同，未替换；镜像仅确认分发185/186。集群每节点1CPU，185系统CPU请求已满；187镜像分发、课堂容量及业务网关接入待后端/运维。未修改001/002及原网关。原生Knowledge学生同步与个人融合仍待办。本地后续名称/端口参数尚未进入该旧验收镜像，详见[参数约定](docs/agents/deliverables/2026-12-16-运行时参数与运维交付约定.md)。

## 教师知识库复用与业务场景补充

已读取ZP示例JSON及平台截图。原教师知识库是自定义Ingest/Search组件加工作流编排，个人知识库应复用该路径，补个人表/文档操作与双来源检索，不另起学生管理服务。已形成[资料关键词与业务映射](docs/agents/deliverables/2026-12-16-知识库复用路径与资料搜索关键词.md)，供用户交ChatGPT搜集材料；未自行开展网上搜集。

## 教师多知识库设计确认

教师可创建多个知识库，“首饰设计”和“AIGC 3D 打印”分开管理；拟用knowledge_base_id区分文档、授权、发布与学生只读副本。当前仅设计确认，尚未实施。后续个人库和融合检索按此方向推进。

## 个人知识库实施计划

用户要求统一使用“教师知识库”。学生库已具备连接与教师知识库副本，但个人向量表/文档CRUD/切分嵌入/双层融合仍需开发，并非仅差配置。已形成[实施与运维交付收口计划](docs/agents/deliverables/2026-12-16-个人知识库与融合检索实施计划.md)，当前尚未执行此阶段开发或远端更新。

## 新优先：学生流水线自助诊断（2026-12-17）

产品提出学生编辑后自助诊断，按12项表格输出；优先拆为静态图规则与指定运行Trace分析，不能用Trace替代运行前检查。17863指定Flow普通身份读取200（3节点含封装组件），Trace列表接口200；原生节点配置规则需另建副本覆盖，不能误报自定义节点缺模型/知识库。已形成[需求与实施方案](docs/agents/deliverables/2026-12-17-学生流水线诊断需求与实施方案.md)，本轮仅分析，诊断功能未实现。原知识库主线保留待办。

## 原计划：知识库与联调（2026-12-17）

用户已把230构建目录交运维。AI侧按“教师多知识库与个人库数据契约→入库/按知识库同步→融合检索与Flow→新版本镜像交付”推进；后端并行接现有五意图，运维反馈实际构建版本及K8s入口。首批教师知识库为“首饰设计”“AIGC 3D 打印”，个人知识库独立来源。工作分工、最小验收与版本边界见[12月17日工作安排](docs/agents/deliverables/2026-12-17-知识库改造与运维联调工作安排.md)。

## 入库材料与教师工作流安排（2026-12-17）

用户提供首饰AI设计PDF和图像提示词MD，拟分别进入“首饰设计”和“AIGC 3D 打印”的相关主题。采用文件解析/切分/嵌入/写入Workflow，建议在7860用独立普通教师测试账号teacher_001，尚未创建；学生001/002保持只读副本角色。PDF解析依赖与教师受控写入凭据待核对。见[安排](docs/agents/deliverables/2026-12-17-入库工作流与教师账号安排.md)。本轮只分析。

## 原生RAG方案评估（2026-12-17）

7860实际有Read File/Split Text/Knowledge；teacher_001原生知识库列表为空，当前teacher_kb为自建结构，不被原生Knowledge登记识别。已完成[方案比较](docs/agents/deliverables/2026-12-17-原生RAG与适配组件方案对比.md)，下一步优先原生Knowledge小样本验证，再决定存储适配；尚未更改线上Flow或资料。

## 原生Knowledge实施进展（2026-12-17）

已按用户要求搭建纯原生入库/检索Flow：Read File→Split Text→Knowledge→Parser→输出。teacher_001两库写入外部PostgreSQL native_teacher，PDF78片段、MD137片段，重复入库新增0，检索有结果。补齐pgvector依赖并将7860切换同版本补充镜像。学生副本/个人融合尚未迁移。自建teacher_kb未删除，已给用户[手动删除命令及交付](docs/agents/deliverables/2026-12-17-原生Knowledge入库检索交付.md)。

## 原生召回接入问答链路（2026-12-17）

已复跑两条原生检索均200，并只读参考用户指定五意图画布的通用问答分支，新建teacher_001两条六节点原生问答Flow（首饰设计ace403f4…、AIGC3D打印2fa40a0a…）。两次检索→提示词→模型回答均200且引用文档名，原参考画布未修改。[问答链路交付](docs/agents/deliverables/2026-12-17-原生Knowledge接入参考问答链路实测.md)。未完成全五意图替换、学生副本或个人融合。

## 画布缺线修复完成（2026-12-17）

用户反馈纯检索和问答画布缺线。只读核查两条纯检索线上边数3→1，首饰问答6→5，AIGC问答暂6；Knowledge输入可见性和输出selected元数据不一致，前端清理规则会丢弃边。镜像内已有模式重同步实现，仍需定位浏览器刷新为何未保留规范状态。已改为原生mode更新规范化节点及恢复边，实际Chromium四条打开/保存PATCH200/刷新后均保留3/3/6/6边；服务端保存元数据正确，两条问答复跑200且引用文档名。[原因分析](docs/agents/deliverables/2026-12-17-Knowledge画布缺线原因分析.md)。修复过程不改知识库数据，不改上游源码，未重启服务。

## 流水线诊断方案修订

用户要求调查原生实现并不增加定位/未核验展示项。已查到前端validateNodes/validateEdge、cleanEdges和运行前错误列表，以及build事件与Trace接口；未发现现成12项综合诊断。优先复用，撤回预设新增diagnostics接口。基线改为17863五意图0429e7d5…（14节点19边，已只读确认），原图未改。[原生能力调查](docs/agents/deliverables/2026-12-17-流水线诊断原生能力调查.md)。

## 诊断清单差异与范围更新

用户允许新增必要项。已逐项比较12项产品规则与原生检查，确认flowStore.ts属于前端；建议复用必填检查，补任务可达性/端口模式一致性，运行后复用build/Trace分类。节点定位、范围状态作为可选设计，错误/警告与未执行说明分开。[差异分析](docs/agents/deliverables/2026-12-17-诊断清单差异与产品修订建议.md)。本轮未改功能或线上画布。

## 原生流水线检查可复用清单

已将原生检查、画布清理规则、运行事件和Trace证据分别列出，并对应产品12项，见[清单](docs/agents/deliverables/2026-12-17-原生流水线检查可复用清单.md)。可直接复用空画布/可见必填/字典/部分循环检查；全图连通、聊天I/O、孤立节点及产品统一错误分类仍需补齐。未实现新功能。

## 原生检查首版范围确认

用户确认先按原生已有实现，不新增诊断规则。学生浏览器运行前复用现有前端校验，学生实例后端提供执行错误/Trace；无须另起容器服务或在Flow加诊断节点。独立只检查按钮/产品表仍需前端接已有函数，不是现成配置项。先在17863五意图副本做原生功能验收，见[使用与验收安排](docs/agents/deliverables/2026-12-17-学生实例原生检查使用与验收安排.md)。本轮未修改功能。

## 学生副本原生静态HTTP接口实测

副本d4e8ebb8…实际12节点6边，无ChatInput/SmartRouter；GET仍200。/validate/prompt携带节点时能解析变量、缺右括号返回500，但空模板200、不带节点直接空变量；/validate/code合法/非法示例均403（策略禁用）。未执行或修改Flow。原生前端校验不等于HTTP接口能力，见[实测](docs/agents/deliverables/2026-12-17-学生副本原生静态接口实测.md)。

## 原生运行后错误诊断核查

已只读核对17863历史Trace：断线副本无记录，原五意图有1条ok记录，四个顶层节点均ok。原生支持运行错误与Trace状态/耗时/节点error，产品统一分类和修复建议仍需整理。本轮未执行Flow、未制造故障，不能标记错误场景验收通过。见[核查记录与接入分工](docs/agents/deliverables/2026-12-17-原生运行后错误诊断核查.md)。

## 流水线诊断前端交接

已补充17863学生001的表单登录接口、access_token获取与Bearer调用示例，以及原生页面登录态复用、跨域/代理说明；密码与实际Token单独交接，不写入文档。本次仅更新说明，未改账号或部署。

用户要求直接提供前端文档，已形成[前端对接文档](docs/agents/deliverables/2026-12-17-流水线诊断前端对接文档.md)，包含原生静态函数签名/调用、Trace接口字段/鉴权/测试入口与验收要求。分工已明确：前端接按钮、原生校验及结果展示，首版不负责补齐产品12项；ZJ/Codex提供文档、环境、Flow与验收协助，本阶段不开发Python规则模块或诊断服务。后端暂不新增或调整诊断接口；新增规则另行确认需求、负责人及排期。未改镜像或线上Flow，文档已完成、前端接入待实施。

## 当前进展


| 任务 | 状态 | 负责人或协作方 | 下一步或完成依据 |
| --- | --- | --- | --- |
| 教师多知识库入库Workflow | 两Flow入库与重复执行实测通过 | ZJ/Codex | 7860已创建普通teacher_001；teacher_kb结构及受控写入角色就绪，PDF入首饰设计84片段，MD入AIGC3D打印105片段。两Flow重复运行changed=false，失败不覆盖旧版；导出JSON不含实际凭据。个人库/管理删除/发布同步尚待实现。[交付与实测](docs/agents/deliverables/2026-12-17-教师多知识库入库Workflow交付.md)。[明确待办](docs/agents/deliverables/2026-12-17-入库工作流与教师账号安排.md#明确待办与交付标准) |
| 230 内网 Demo 部署 | 已完成 | 你 | 部署状态由你确认。[Demo 入口](http://192.168.100.230:7860/) · [服务器部署记录](ai-research-notes.md#截至-2026-12-04-的验证进度) |
| 230 实例与向量库核查 | 核查及内网开放实测完成 | ZJ/Codex | 2026-12-16 确认 7860、17861、17862 共三个 Langflow 实例，健康与版本接口均通过，均为 1.13.5。PostgreSQL 16.16 已启用 pgvector 0.8.7，珐琅表 241 条、1024 维。另核对原Demo实际运行进程已使用PostgreSQL应用库，应用表45个Flow/2个用户，状态卷无SQLite文件，无需该实例数据库切换。按用户要求仅绑定 192.168.100.230:5432，工作机协议握手、两学生实例原连接与内网登录均通过，保留原卷与三个网络，三个 Langflow 健康检查通过。见[核查与连接记录](docs/agents/deliverables/2026-12-16-230实例与向量库核查.md) |
| 230 演示验收 | 同步 API 通过 | 你 | Langflow 1.13.5。工艺问答、练习副本补线保存后重跑、合成图片点评及无图提示均通过。学生画布与业务网关仍待联调。[验收结果与后端/前端接口](docs/agents/deliverables/2026-12-11-230演示验收与联调说明.md) |
| 珐琅 RAG、学生模板、六图作品反馈 | 已完成原型 | 你 | 可复用 12 题回归和六图结果。试点质量由教研复核。[预研报告](2026-12-04-Langflow预研进展.md) · [RAG 实验](enamel-rag-eval/README.md) · [视觉实验](enamel-visual-eval/README.md) |
| 学生测试账号 | 已创建，浏览器验收待办 | 你 | `student_demo_01` 用于当前 230 单实例的功能试验，已启用并验证普通用户登录。学生空间按会议确定的隔离方案验证。[账号与隔离核查](docs/agents/deliverables/2026-12-11-账号与隔离能力核查.md) |
| 17861 独立学生验收容器 | 部署与接口直调通过 | 你 | Langflow 1.13.5，内网健康检查通过。已注册只读检索组件并导入参考 Flow。两组模型地址和 Key 已按同名变量注入，容器内直调 `deepseek-flash` 和 `BAAI/bge-m3` 均返回 HTTP 200，向量为 1024 维。[独立学生容器验收](docs/agents/deliverables/2026-12-11-独立学生容器验收.md) |
| 受控团队 RAG 与交接样例 | 端到端试点样例通过 | 你，后端配合 | 17861 连接 241 个珐琅片段，表权限核验为只读。独立问答通过直接问答、口语改写、教材未覆盖。已导出模板并附后端调用样例。[业务交付](docs/agents/deliverables/2026-12-11-Smart-Router五意图业务交付.md) |
| Smart Router 五意图 Flow | 业务模板已交付，试点样例通过 | 你，后端配合图片入口 | 三份 JSON 在 17861 重新导入后，11/11 业务样例通过。独立题集、真实作品、Meshy 和网关仍待联调。[业务交付](docs/agents/deliverables/2026-12-11-Smart-Router五意图业务交付.md) |
| 运维镜像构建与部署交接 | 用户已交230构建目录，待K8s部署回报 | ZJ、运维、后端 | 最新镜像langflow-jewelry:2026-12-16-pg，230构建上下文/data/aigc/langflow/student-pg-20261216/build。当前仓库student-runtime含Dockerfile/start-runtime.py/组件/模板，全部外部PostgreSQL DSN；独立PVC保留附件配置。旧12月15日构建路径不再作为最新交付。[部署验收](docs/agents/deliverables/2026-12-16-双学生PostgreSQL容器部署验收.md) |
| 17862 构建镜像手动启动 | 持久化修复后，用户重建确认通过 | ZJ | 用户日志确认镜像构建、独立网络与状态卷创建、数据库迁移及服务内健康检查通过。用户复测宿主 /health 与 /api/v1/version 均通过，网页登录成功。已定位数据库别名在新网络中解析失败；ZJ 将 PostgreSQL 加入测试网络后解析成功，已复测查询成功，片段数为 241。已导入 general_qa，用户在 Playground 提问成功；通过 monitor/messages 读到两条历史，答复包含凹陷区域与 §6.3.3、§3.3 出处。重建发现 SQLite 未落卷，原 Flow 与历史未恢复；已显式指定状态卷数据库路径，新导入 Flow 经再次销毁重建后保留，登录通过，ZJ 再次手动 force-recreate 后确认可恢复。[Compose 操作手册](docs/agents/deliverables/2026-12-15-Docker-Compose操作手册.md) |
| 团队管理 API | 临时资源增删改查实测通过 | ZJ/Codex、后端接入 | 17862 团队创建、查询、改名、停用、删除及成员添加/移除通过；临时团队和用户已清理。权限执行仍待接入。[实测记录](docs/agents/deliverables/2026-12-16-团队管理API实测.md) |
| 团队权限、Flow 共享与跨组访问 | 普通身份实测完成，团队共享未生效 | ZJ/Codex、后端授权实现 | PRIVATE Flow 对同组/异组用户均不可见、不可修改；team read 共享创建成功但同组仍404。PUBLIC 对异组及匿名也可读，恢复 PRIVATE 后拒绝。只证明指定 Flow 接口边界，未验收执行/文件/RAG。[实测记录](docs/agents/deliverables/2026-12-16-团队权限与Flow共享实测.md) |
| 双学生 PostgreSQL 容器部署 | 已部署，001重建与入口冒烟通过 | ZJ/Codex | 001:17863、002:17864，普通账号student_001/student_002，各自PostgreSQL库与附件卷；三份Flow和专用Key已初始化。教师表只读、跨学生数据库连接拒绝、跨实例Key拒绝。001重建保留状态且一条Smart Router请求返回200。[部署验收](docs/agents/deliverables/2026-12-16-双学生PostgreSQL容器部署验收.md)。源库连接隔离与K8s待办；用户确认旧17861/17862均为测试数据，不迁移；12月17日旧容器仍停止保留，pilot目录已删除，详见清理核查 |
| 学生 PostgreSQL 初始化与教材复制 | 用户实测通过，新学生实例已使用副本 | ZJ、后端/运维配合 | 001/002独立库各241条，teacher_read_only=true；已完成容器/普通用户/Flow/Key初始化与跨学生连接拒绝测试。源库CONNECT允许但源表SELECT拒绝，连接层收紧由后端/运维跟进。[脚本与结果](docs/agents/deliverables/2026-12-16-学生数据库测试脚本与后端分工.md) |
| 平台与学生实例联调 | 部署基线完成，待业务平台接入 | 后端、前端，ZJ配合 | 五意图首版范围已确认。后端负责身份/实例/会话/作品映射、文本/图片调用、正式开通同步和生命周期；ZJ提供镜像、Flow与AI行为。先收口17863/17864当前接口说明，落实对接人和联调时间。[后续安排](docs/agents/deliverables/2026-12-16-工作推进安排.md) |
| 2D/3D 反馈与 Meshy 指标 | 待办 | 你、教研、后端 | 先补真实 2D/3D 样本。Meshy 先模拟可用、缺字段和失败，再接后端脱敏回包 |
| 独立场景入口与多轮交互 | 五意图入口已提供，多轮和页面待补齐 | ZJ、ZP、前后端 | 后端先接Smart Router统一入口；按页面需要复用或补独立模板。当前组件未显式传入历史，需明确上下文策略；聊天持久化不代表模型已使用历史。图片预览/下载问题待核查 |
| 教学数据与知识库管理 | 教师只读副本已支持，个人RAG待实现 | ZJ 整理，ZP/教研/后端配合 | ZP 暂未提供样本。先找后端获取现有测试作品响应与原图，同时由 ZP 协调教学资料，补建模/打印/切片数据；明确教师可见范围与归属；当前仅教师表检索，个人资料入库/融合未实现，创意和提示词分支尚未调用RAG。[双层设计覆盖核对](docs/agents/deliverables/2026-12-16-双层RAG设计覆盖核对.md) |
| 产品场景与年底验收范围 | 首版逻辑已与 ZP 对齐，入参待后端 | ZJ 负责推动，ZP/前后端配合，leader 确认资源 | ZP 同意创意设计和作品质量检查按当前逻辑及提示词做首版；本次未提供数据，入参转后端确认。[沟通结果与后端问题](docs/agents/deliverables/2026-12-14-ZP需求对齐提纲.md) |
| 绩效文件提交 | 已提交 | ZJ → Leader | ZJ 已确认提交给 Leader |
| 视频项目交接支持 | 持续支持 | ZJ、FFS | 纪要记录已交资料并沟通三次，接下来审阅文档、反馈问题与集中答疑，跟踪 FFS 实际接手原项目 |
| 首个实验室试课 | 待协调 | leader、教研、研发 | 确认对接人、人数、试课日期、资料授权与验收范围 |

## 阶段归档

2026-12-17 同步更新230实例与向量库核查文档：补充清理后运行状态，初次三实例结果标记为历史，恢复命令改为原Demo及当前001/002，不再启动旧build-test。

2026-12-17 用户清理后只读复核：230的student-runtime-pilot目录及231的langflow-build-20261215目录已不存在；230的ops-build-20261215、langflow-build-20261215仍存在，两个旧容器均停止且旧卷保留。新001/002健康、原Demo与PostgreSQL运行。见[清理核查](docs/agents/deliverables/2026-12-16-旧构建与试点目录清理核查.md#12月17日清理后复核)。本次仅更新记录。

2026-12-16 按用户要求对230旧pilot/build-test执行docker stop，复核两者均exited/running=false；ops-build无独立容器。新001/002、原Demo与PostgreSQL均仍运行，未删除容器/目录/卷。证据见[清理核查](docs/agents/deliverables/2026-12-16-旧构建与试点目录清理核查.md#按用户要求停止旧实例)。

2026-12-16 用户确认尚未将Dockerfile交给运维，K8s交接仍待实际发送；已修正student-runtime/README.md过时的未部署描述与旧镜像标签，补充230最新目录构建命令及完整上下文要求。交接应包含Dockerfile/start-runtime.py/enamel/flows及说明，不含运行凭据；本次未重新构建或发送材料。

2026-12-16 完成[旧构建与试点目录清理核查](docs/agents/deliverables/2026-12-16-旧构建与试点目录清理核查.md)：231仅有旧langflow-build-20261215构建包，ops-build与pilot实际在230；旧目录均不属于下一阶段PG基线。旧pilot/build-test容器已停止，建议先移除对应旧容器再由用户手动删运行目录，保留原Demo、数据库及student-pg-20261216。本次只读核查，未删除服务器资源。

2026-12-16 按用户要求整理本阶段代码和文档提交（3f5d7c4）：双学生PostgreSQL运行、教师知识库副本同步工具、镜像与运维交接、团队能力实测。凭据已排除，提交前静态与配置保护检查通过；实际部署证据见双学生验收记录。

## 文档怎么维护

2026-12-16 服务器重启后核查：原 Demo、构建测试及 PostgreSQL 已停止，本地镜像仍在；原 Demo 的 pull_policy=always 导致 up 尝试拉取镜像。已补充[手动恢复说明](docs/agents/deliverables/2026-12-16-230实例与向量库核查.md#服务器重启后的手动恢复)，本次未启动服务。

2026-12-16 补充原 Demo `.env` 核查：两个被 Compose 引用的密码变量与运行环境一致；四个模型变量未注入原 Demo 容器；原 Demo `.env` 不含 `ENAMEL_READONLY_DSN`。该核查未改配置或重启。随后按用户要求创建同事读写账号 `pgv_collab_rw`，仅授权两张现有向量表，内网登录、读取与零行 DML 验证通过，业务数据未改；密码保存在服务器权限 600 的独立文件。详见[核查记录](docs/agents/deliverables/2026-12-16-230实例与向量库核查.md)。

| 文档 | 何时更新 |
| --- | --- |
| 本台账 | 每次推进后只改有变化的条目。记录状态、下一步、阻塞和证据。可用待办、进行中、待协调、已完成。部署完成与验收完成分开记 |
| [日期交付记录](docs/agents/deliverables/README.md) | 有可复用的交付、独立实测结果、重要决定或阻塞分析时，按 `YYYY-MM-DD-主题.md` 新建。同日同主题继续更新同一篇，并在台账挂链接 |
| [测试数据征集与验收清单](docs/agents/deliverables/2026-12-10-Langflow测试数据征集与验收清单.md) | 样本范围、标注规则、使用授权或验收口径变更时更新 |
| [leader 方案](leader-plan-v2.md) · [工作安排与风险核对](2026-12-10-Langflow-v2工作安排与风险核对.md) | 前者是需求和分工依据。后者记录阶段计划与风险，范围、分工或重大决定变化时更新 |
| [预研报告](2026-12-04-Langflow预研进展.md) · [预研笔记](ai-research-notes.md) | 作为阶段和部署依据引用。发现事实错误时更正。新增实测写进日期交付记录 |

## Langflow 上游参考

- [官方 Starter Projects](../langflow/src/backend/base/langflow/initial_setup/starter_projects/) · 先对照已有模板和本仓库的珐琅 Flow，再决定哪些节点需要自建。
- [Workflow API Quickstart](../langflow/docs/docs/API-Reference/workflow-api-quickstart.mdx) · 查看 API 和流式调用样例。
- [Smart Router 源码](../langflow/src/lfx/src/lfx/components/llm_operations/llm_conditional_router.py) · 核对路由输入、分支和 Else。
- [版本路由源码](../langflow/src/backend/base/langflow/api/v1/flow_version.py) · 核对原生版本能力。接口承诺以 230 实际镜像的实测为准。

2026-12-16 后续提交归档：运行时项目/容器名、端口与健康检查联动，运维运行参数样例，双层RAG覆盖核对、资料关键词及平台场景、多教师知识库设计。新增运行参数尚未远端构建验证，知识库改造仍处于规划阶段。
