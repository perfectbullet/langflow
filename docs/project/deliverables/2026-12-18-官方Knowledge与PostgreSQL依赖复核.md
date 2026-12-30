# 官方Knowledge与PostgreSQL依赖复核

用户要求重新查看本地Components文档，并明确旧知识库不必保留。本轮仅核查资料，不安装依赖、不删除旧表、不切换实例；此前切换依赖镜像的SSH命令被用户拒绝执行，仅本地新增compose.knowledge-image.yml草案，不能记为已部署。

## 更正

应表述为：当前17863所用固定摘要基础镜像已有psycopg、psycopg2驱动，可以连接PostgreSQL，也已实跑原生SQL向量查询；缺少的是官方Knowledge的Postgres后端要求的可选Python pgvector包。不是“官方没有PostgreSQL支持”，也不能推断全部官方镜像都缺同一包。

## 文档与源码对应

| 路径（位于/home/zj/aigc/langflow） | 实际说明 |
| --- | --- |
| docs/docs/Components/sql-database.mdx | SQL Database支持SQLAlchemy兼容数据库，明确列出PostgreSQL |
| docs/docs/Components/knowledge-base.mdx | Knowledge入库/检索使用创建知识库时选定的DB Provider；业务画布不必写SQL |
| docs/docs/Components/bundles-pgvector.mdx | 官方维护的PGVector向量存储集成，读取/写入PostgreSQL向量库 |
| docs/docs/_partial-bundle-lfx-bundles-install.mdx | bundle额外集成是opt-in，PGVector页面引用此说明；不能把页面存在等同当前镜像已安装全部依赖 |
| src/lfx/src/lfx/base/knowledge_bases/backends/postgres.py::_require_pgvector | 明确import pgvector.sqlalchemy.Vector，缺包会提示安装langflow[pgvector]扩展 |
| pyproject.toml的pgvector extra | 声明langflow-base[pgvector]==1.13.5，依赖为可选扩展 |

PostgreSQL驱动、服务端pgvector扩展、客户端Python pgvector包是三项不同依赖。服务端扩展负责vector列与距离运算；Python包为Knowledge的SQLAlchemy映射等提供类型支持，已有服务端扩展不能替代此import。

## 对当前迁移的决定

正式方向按用户要求采用Knowledge体系，不继续把“原生SQL拼接向量查询”作为这次知识库迁移的目标。独立PGVector bundle是另一种向量存储组件，不应替换概念后声称已接Knowledge管理。

优先参照7860已通过的Knowledge入库/检索，创建新的首饰设计和AIGC3D打印知识库，使用用户提供的PDF/MD；旧自建知识库不再是必须保留或必须迁移的前提。实际清理旧表应列清范围，保留学生应用库、Flow、账号与聊天等非知识库数据。本轮不执行清理。

576705cc备份业务在结构上具备迁移条件：5个自定义EnamelPGVector可换Knowledge Retrieve，Prompt/模型/视觉主线可复用；仍需实际验证新知识库登记、原图传递、别名组件更新、Else与分支执行。尚未宣称该备份已迁移或跑通。

官方基础镜像若缺可选依赖，补充官方节点运行依赖不等于加入自定义业务组件。后续需按目标版本补齐最小依赖，再在17863验证，不能把SQL节点成功直接当作Knowledge后端依赖齐全。
