# Langflow 项目工作台账

最近更新：2026-12-30。工作目录：`/home/zj/aigc/langflow`；当前分支：`project/v1.14.1`。

## 当前目标与工作方式

围绕首饰设计教学实训，推进业务需求对齐、后端联调、知识资产建设和平台交付。需求与分工依据 [Leader 方案](docs/project/plans/leader-plan-v2.md)，具体执行以用户最新决定为准。

- 当前在本仓库开展工作，平台源码继续维护在 `src/`，部署入口继续使用 `docker_example/`。
- 用户已调整迁移范围：优先保留文档，由用户选择性复制；工作流在 230 上已有，暂不批量迁入本地工作流、评估脚本及测试数据。此前一次性全量迁移任务书作为历史方案留存，不再作为当前执行计划。
- 本台账为当前工作入口；历史流水保留在 [迁移前台账](docs/project/archive/WORK_STATUS-before-merge.md)。旧仓库尚未移走，完整迁移、路径修复和验收尚未完成。
- 远端状态以下方历史记录为依据，本次整理未登录服务器；历史运行成功不代表当前在线状态或本地模板一致性已验证。

## 环境与版本

| 环境或产物 | 已有记录 | 当前边界与下一步 |
| --- | --- | --- |
| 本地源码 | `project/v1.14.1`，整理时 HEAD 为 `ff72e205bc`；附件后缀修复提交 `956c345847` | 本地源码、部署说明和项目文档在本仓库维护；部署前另核对提交与构建输入 |
| 230 开发测试 | 入口 `192.168.100.230:7860`；部署目录 `/data/aigc/langflow/docker_example`；历史运行版本 1.14.1 | 四份单分支实训在 12 月 29 日有运行结果；当前版本和健康状态未重新核查 |
| 230 共享 PostgreSQL | 历史实查连接上限为 2000，服务同时供 185 的多个 Langflow 实例使用 | 数据库变更影响多个实例；原故障 Flow 和课堂并发仍待复测 |
| 185 后端联调 | tar 构建包已由用户交给后端；此前有 K8s 学生实例部署与恢复证据 | 最新构建、实际镜像、Pod 状态及业务验收待后端反馈，不能用 230 的结果代替 |
| 已发布镜像 | `harbor.zenking.cc/edu/langflow:1.14.1-pgvector-pngfix-20261224`；成品 digest：`sha256:f735526c51460340a7a2ca2c6b9943955cb32dd89c0fa3ab7ecc15a76fc7d0f0` | 属于历史交付记录；基础镜像 digest、185 实际运行 digest 需交付时补核 |

部署文件、四文件同步范围、构建和回退命令以 [部署说明](docker_example/README.md) 为准，操作前阅读 [部署规则](docker_example/AGENTS.md)。本轮只整理本地文档，不构建镜像、不重启服务、不修改线上 Flow 或数据库。凭据由受控环境配置或 Credential 提供，不写入台账。

## 当前主线与待协调事项

| 事项 | 状态与已知进度 | 下一步与阻塞 | 证据 |
| --- | --- | --- | --- |
| 产品需求与首版范围 | 待协调。已有五意图方案和产品设计对照，但全量需求对齐未闭环 | 与张鹏确认 2D 辅导的输入输出、页面入口、会话上下文、交付边界及验收范围；确定前后端对接人、时间和真实样本 | [产品设计与 Flow 对照](docs/project/deliverables/2026-12-25-张鹏产品设计稿与五意图Flow对照梳理.md) · [入口策略](docs/project/integration/2026-12-29-张鹏-单分支实训模板与业务入口兜底策略.md) |
| 185 附件修复交付 | 待后端验收。构建包已交付，230 大小写 PNG 与 PGVector 回归有通过记录 | 收集构建结果、实际镜像、Pod 状态及 Playground/业务输出；Git 模块导入报错单独跟进，不能仅凭截图判定启动失败 | [后端交付单](docs/project/deliverables/2026-12-24-Langflow附件修复后端交付.md) · [启动日志复核](docs/project/deliverables/2026-12-25-230启动日志复核.md) |
| 教材资产与解析质量 | 方案已整理，实施暂缓。排除 09 后为 9 本、1498 页；《金工实习》7 个表格块正文和图片路径为空 | 先核验缺失表格、资料授权、章节与图表来源规范，并完成人工解析质量对比。按用户要求暂不加工教材、建库或入库；原解析输出和脚本尚未迁入本仓库 | [知识资产与 Ragas 方案](docs/project/deliverables/2026-12-24-DSH与MinerU知识资产及Ragas评测方案.md) · [MinerU 测试记录](docs/project/deliverables/2026-12-22-MinerU解析测试.md) |
| Knowledge 与持续评测 | 待实施。主线顺序为数据资产 → 知识库 → Ragas；双库问答已有端到端试验 | 资产规范确认后，验证来源元数据、去重、证据召回及引用准确性，再建立固定题集和基线。未启动 Ragas 正式评测 | [双库交接](docs/project/deliverables/2026-12-22-双知识库Flow与认证对话交接.md) · [评估入门安排](docs/project/deliverables/2026-12-21-教师知识库与Datasets评估入门安排.md) |
| Deep Agents 独立实践 | 技术已选，首个场景为 2D 作品辅导；当前为调研和方案阶段 | 确认独立 LangChain RAG 与复用 230 Knowledge 的边界，再确定最小实验；不预设直接读写 Langflow 内部表，不将方案中的 10 本范围视为已批准 | [路线梳理](docs/project/deliverables/2026-12-25-今日工作安排与Deep-Agents路线梳理.md) · [Knowledge 与独立实践](docs/project/deliverables/2026-12-25-Langflow-Knowledge实现与Deep-Agents独立实践.md) |
| 后端身份、共享与学生隔离 | 用户已确认教师共享与学生隔离在其覆盖范围内通过；早期两学生身份均为超级用户 | 交付时写清实际覆盖的身份和接口；生产自动开通、Knowledge 发布/更新/撤销、个人库融合及恢复按正式目标环境补验，不沿用早期 SQL 副本结果证明原生 Knowledge 全链路完成 | [三账号联调安排](docs/project/deliverables/2026-12-21-后端三账号知识库与模板共享隔离联调安排.md) · [两学生早期记录](docs/project/deliverables/2026-12-22-后端两学生账号联调核对.md) |
| 稳定性与容量 | 待复测。共享库连接上限已提高；曾出现连接槽不足、worker `Errno 24`、退出异常和组件导入锁问题 | 收集 185 原故障 Flow 的日志、FD 峰值和复测结果；确认课堂人数、扩容触发条件与资源容量。230 剩余 MCP 403、CORS 提醒需分别核查 | [稳定性汇报](docs/project/deliverables/2026-12-22-Langflow稳定性问题汇报.md) · [学生 Trace 排查](docs/project/deliverables/2026-12-18-学生Trace报错排查.md) |
| 前端便签与流水线检查 | 待前端接入/反馈。首版已确定复用原生校验和 Trace，不新增诊断服务或规则 | 下次联调提醒周净反馈模板便签保存后重开被翻译覆盖的问题；确认检查按钮和错误展示的接入验收，错误场景不能以成功 Trace 代验 | [前端对接文档](docs/project/deliverables/2026-12-17-流水线诊断前端对接文档.md) · [原生能力清单](docs/project/deliverables/2026-12-17-原生流水线检查可复用清单.md) |
| 真实教学验收 | 待协调。现有结果主要为试点和专用测试样本 | 补真实 2D/3D 作品、教研质量复核、Meshy 脱敏回包及缺字段/失败样例；确认实验室试课对接人、人数、日期、授权和验收标准 | [测试数据与验收清单](docs/project/deliverables/2026-12-10-Langflow测试数据征集与验收清单.md) · [业务交付边界](docs/project/deliverables/2026-12-18-后端口头对接后的交付边界梳理.md) |

## 230 工作流基线

以下均为 2026-12-29 的历史实测，验收范围为 230，未覆盖 185。四份私有副本创建、修改及回读记录见 [四份单分支实训](docs/project/deliverables/2026-12-29-230四份单分支实训.md)。

| 用途 | 230 Flow ID | 最近记录与限制 |
| --- | --- | --- |
| 创意引导 | `26b7345e-44d5-48e1-9c89-f1aaa6b5c73a` | 6 节点、6 连线，银质月亮吊坠样例有输出 |
| 提示词写作 | `51838600-e674-4bfa-a606-d23f44875b6e` | 6 节点、6 连线，同题材样例有输出 |
| 2D 设计稿评审 | `bb2813d0-5e2f-4941-8260-85264cc5e9b8` | 7 节点、8 连线，视觉与反馈节点直连 deepseek-flash 后图片复测通过 |
| 3D 工艺评审 | `81e79e5c-6a39-4f26-abc2-31d4cc555313` | 7 节点、8 连线，同样直连后通过；引用占位编号已修正复测，输出包含 CAD 测量确认和终审提示 |

原画布 `936b8a87-1a07-49b9-971b-8429011668b8` 在上述操作后回读一致。本地业务模板尚未迁入或与线上导出逐一比对；后续如需版本化交付，先从获授权的环境导出并脱敏，再建立提交与 Flow 版本对应关系。

## 本地文档整理状态

- 已有目录：`docs/project/plans/`、`deliverables/`、`integration/`、`reports/` 和 `archive/`，用于方案、交付记录、联调资料、报告和历史原文。
- 根目录本台账已按当前工作方式重建，归档台账原文保留。项目资料按主题归档。
- 历史文档仍可能含旧路径和脚本链接；脚本、数据、工具配置及敏感环境文件未作为此次文档整理内容导入。旧文档中的运行命令应先按当前目录核查。
- 后续按需更新根目录协作规则及 `docker_example/AGENTS.md` 的旧台账引用；当前部署规则中仍有指向旧仓库的文字，不能据此继续维护两份台账。
- 原有未跟踪文件 `docs/features/langflow-architecture.pdf` 保留原样。迁移备份位置为 `/home/zj/aigc/langflow-migration-backup-20261230/`，已验证 Git bundle，完整恢复演练和迁移验收未完成。

## 下一步计划

1. 继续在当前仓库工作，按用户选择补齐必要文档，优先修正后续会实际使用的链接和协作入口。
2. 并行收集 185 后端构建/Pod/业务验收结果，与产品侧确认 2D 辅导及首版联调边界。
3. 梳理教材来源与 7 个缺失表格的核验材料，确认资产规范和 RAG 接入边界；教材加工、建库与入库保持暂缓，等待用户后续安排。
4. 上述边界明确后，按资产 → Knowledge → Ragas 推进，并安排 Deep Agents 最小独立实验和真实教学验收。

## 证据索引与维护方式

2026-12-30 确认本地 Python 开发统一使用 uv，230 工作流 API 改用账号登录后的访问令牌或 Cookie。详见[今日问答与验证记录](docs/project/deliverables/2026-12-30-项目迁移与工作流API及开发环境问答.md)。

[平台架构速览](langflow-architecture.md) · [Leader 方案](docs/project/plans/leader-plan-v2.md) · [后端登录说明](docs/project/integration/backend_longin_langflow_doc.md) · [历史报告](docs/project/reports/progress-ONLINE.md) · [预研报告](docs/project/archive/2026-12-04-Langflow预研进展.md) · [迁移前完整台账](docs/project/archive/WORK_STATUS-before-merge.md)

后续只更新有变化的任务状态、下一步、阻塞和证据。阶段交付或独立实测写入 `docs/project/deliverables/YYYY-MM-DD-主题.md`，再从本台账链接。部署完成、接口通过和业务验收分别记录；线上证据注明环境及日期，源码提交、基础镜像、成品镜像与 Flow 版本分别记录，缺少证据时标记待核实。历史流水和与 Langflow 无直接关系的工作留在归档，不重新列为当前待办。
