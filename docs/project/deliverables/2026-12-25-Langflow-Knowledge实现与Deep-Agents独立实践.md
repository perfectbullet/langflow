# Langflow Knowledge 实现与 Deep Agents 独立实践

用户希望先独立实现 RAG with Deep Agents，再研究与 Langflow 的结合。本记录解释 Knowledge 的本地源码实现与独立实践的边界，未执行入库、建库、模型调用或开发。

## 依据与版本

- 本地 Langflow 源码 `c000be45b6c5f8d77080e374cdef52e15de07543`；此前 230 版本接口返回 1.14.1，但未核对线上运行镜像源码与该提交逐字节一致。下述实现均指本地代码，线上行为须单独验证。
- 本地 Deep Agents `033dd332eca0b476231f45adf6575137bd0367ec`；教程为 [RAG-with-Deep-Agents](/home/zj/learn_something/deepagents/docs/RAG-with-Deep-Agents-教程.md)。

## Knowledge 是什么

Knowledge 是 Langflow 的知识库资产管理与检索能力，包含前端页面、后端 API、知识库配置记录、入库任务、向量存储后端和画布组件。它管理知识材料及检索，Agent/LLM 根据检索结果回答属于后续工作流。

```text
创建：页面 → API → 知识库配置记录（所属用户、Embedding、存储后端）
入库：文件/Flow 数据 → 文本提取或表格数据 → 分片 → Embedding → 向量后端
检索：问题 → 相同 Embedding → 向量相似度搜索 → 片段、分数、可选元数据
回答：下游 Prompt + 模型根据片段生成回答
```

## 创建与管理

- [创建 API](/home/zj/aigc/langflow/src/backend/base/langflow/api/v1/knowledge_bases.py:671)校验用户、名称与配置，创建按用户和库名区分的记录，保存模型选择及后端配置。新建结果可处于 empty，不代表已经入库或检索成功。
- [KnowledgeBaseRecord](/home/zj/aigc/langflow/src/backend/base/langflow/services/database/models/knowledge_base/model.py)保存用户、名称、embedding 选择、分片设置、后端路由、状态与统计；它是本地源码中的管理记录，不等同于保存所有正文和向量的物理表。
- 文件入库 API、任务状态、分片查看、删除等管理入口与画布上的 Knowledge 组件共同构成资产使用流程。创建和读取均带身份/权限检查；独立程序直接连数据库不会自动经过这些检查。

## 两条入库路径

### 1. 页面上传文件

[文件入库接口](/home/zj/aigc/langflow/src/backend/base/langflow/api/v1/knowledge_bases.py:980)接受文件、分片参数和来源元数据，创建入库任务；[摄取处理](/home/zj/aigc/langflow/src/backend/base/langflow/api/utils/kb_helpers.py:533)逐个文件提取文本、切分并写入后端。

- [文本提取](/home/zj/aigc/langflow/src/lfx/src/lfx/base/data/utils.py:320)：PDF 用 pypdf 文字层，DOCX 提取段落，其他按 UTF-8 文本解码；不等于对 PDF 自动运行 OCR 或解析 MinerU JSON 结构。
- [切分函数](/home/zj/aigc/langflow/src/backend/base/langflow/api/utils/kb_helpers.py:91)使用 RecursiveCharacterTextSplitter；上传接口的默认分片 1000、重叠 200，可配置。文件级来源、分片序号、任务等元数据随分片记录；直接上传 Markdown 不能保证恢复原教材页码。
- 页面上传按来源、分片序号及文本生成稳定 ID；对于内容发生变化、删除旧分片和重新上传等完整生命周期，仍需要在目标环境验证，不能仅凭 upsert 断言自动同步或删除旧数据。

### 2. Flow 中的 Knowledge 入库

[Knowledge 组件](/home/zj/aigc/langflow/src/lfx/src/lfx/components/files_and_knowledge/knowledge.py:1164)可以将 DataFrame 数据按列转换成待向量化内容和元数据。未向量化的字段在该路径会转为字符串；ID 默认根据正文内容哈希，配置 identifier 列时根据指定列计算。两条路径的 ID 规则不同。

这条路径可能更适合后续输入标准化片段和页码等字段，但必须实测元数据、重复内容、更新和删除的行为。样例数据与正式来源先保持独立。

## PostgreSQL + PGVector 存储

[PostgresBackend](/home/zj/aigc/langflow/src/lfx/src/lfx/base/knowledge_bases/backends/postgres.py:318)读取部署环境配置的连接信息，按所有者和库标识形成隔离的存储表名。源代码定义的每个集合表包含 `id`、`document`、`embedding` 和 `cmetadata` JSONB。

首次写入时依据向量实际维度建立表，检查数据库中的 pgvector 扩展，建立元数据 GIN 索引；符合代码维度条件时建立余弦 HNSW 索引。扩展需由数据库环境预先提供。写入按 ID upsert，模型维度不匹配会报错；相同维度不代表不同模型向量可以混用。详见 [表与索引](/home/zj/aigc/langflow/src/lfx/src/lfx/base/knowledge_bases/backends/postgres.py:411)。

以上是 Knowledge 的 PostgreSQL 后端，不代表 LangChain 各种 PGVector 集成使用相同表结构；也不说明现有线上库一定按此源码版本创建。避免独立程序直接写 Langflow 内部表。

## 检索如何工作

[Knowledge Retrieve](/home/zj/aigc/langflow/src/lfx/src/lfx/components/files_and_knowledge/knowledge.py:1769)根据当前用户和库记录找对应后端，按库记录恢复 embedding 配置；query 经相同模型向量化，Postgres 后端按 cosine distance 取 Top K。[检索源码](/home/zj/aigc/langflow/src/lfx/src/lfx/base/knowledge_bases/backends/postgres.py:647)未见关键词检索/融合，当前路径为语义向量搜索。组件可返回文本、分数和可选 metadata，后续还需检验画布的 Parser/输出链路是否保留来源。

Knowledge 能经 Flow 使用不意味着已确认存在可直接调用的独立语义检索 REST API；后续结合时须先核对版本、接口和鉴权。

## 独立 RAG with Deep Agents 的建议范围

建议以用户提供的教程为学习基线，单独搭建实验，不依赖 Langflow 的 Knowledge 注册、内部表或线上 Flow。保持与正式教材资产隔离，先用少量专用测试文本理解：文档→切分→embedding→vector store→检索工具→Deep Agent→回答→检索证据记录。

教程默认示例使用 `InMemoryVectorStore`，进程重启后索引不保留；它将结果写入 Agent backend 并交给子 Agent 分析。先按照教程理解这些机制；对于 2D 助教小范围实验，也可以先让一个检索工具直接返回少量证据，再单独练习卸载与委派。实际配置和工具暴露以本地 SDK 版本为准。

建议逐步选择实验材料：先用小段虚构或获准教材文字验证代码与 RAG 链路，再对接标准化教材资产。当前用户先前要求暂缓实际样例加工、建库、入库；本轮只解释和规划，具体启动另按用户安排。

最终可以比较两条路：独立 Deep Agents 检索自己的实验索引；或用受控 Langflow Flow/API 将 Knowledge 检索封装成工具。是否共享数据要以接口、表结构、embedding、权限、元数据、更新/删除和来源回查实测决定，不因同用 PGVector 就认定可以互读。Ragas 后续对两条路的同一批已审核用例和真实检索结果进行比较。
