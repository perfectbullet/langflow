# 双学生 PostgreSQL 容器部署验收

2026-12-16，根据用户继续部署的授权，在230创建两个新学生实例。原Demo及数据库保持运行，旧17861/17862容器保持停止，其SQLite未迁移。本次为新库的新环境初始化，不是旧实例历史迁移。

## 部署与入口

| 项目 | 学生001 | 学生002 |
| --- | --- | --- |
| 入口 | http://192.168.100.230:17863/ | http://192.168.100.230:17864/ |
| 普通应用用户名 | student_001 | student_002 |
| 容器 | langflow-student-001-langflow-1 | langflow-student-002-langflow-1 |
| Compose 项目 | langflow-student-001 | langflow-student-002 |
| 服务器运行目录 | /data/aigc/langflow/student-pg-20261216/student_001 | /data/aigc/langflow/student-pg-20261216/student_002 |
| 应用与RAG库 | student_db_001 | student_db_002 |
| 数据库账号 | student_001 | student_002 |
| 独立附件卷 | langflow-student-001_student_state | langflow-student-002_student_state |

镜像 langflow-jewelry:2026-12-16-pg，基础镜像固定摘要9d27b8a0020b9220185abf1d521213616d0aef8fae6cc79dafbcd0fa93fead9e，已复用本地缓存构建；构建输出的镜像索引摘要sha256:1c4e2628ae7f72e7695af69e2c4221dd99386838fd269a8bae8ae16e5a1592af，image config ID sha256:55409d412bfc3de35b9aeab405f3b6bf47a74ff1b8568e094e44e4ba8717b798。完整构建目录 /data/aigc/langflow/student-pg-20261216/build。旧langflow-build-20261215目录未因本次新部署而更新，运维应使用本次目录。

使用[compose.image.yml](../../../student-runtime/compose.image.yml)，独立状态卷挂载/app/langflow，不挂宿主组件目录；组件和JSON全部从镜像读取。每容器2GiB内存、4GiB内存加swap上限、1CPU，依次启动。验收末次实际内存约1.253GiB和1.073GiB，仅为测试时刻观测，不是课堂容量承诺；服务器部署前可用内存约3.6GB。

## Flow 与初始化

| 模板 | 学生001 Flow ID | 学生002 Flow ID |
| --- | --- | --- |
| general_qa | 8add43d1-9afc-4471-9ea5-ef9f29448bb9 | 70a21773-299b-4949-a318-4344843ceb96 |
| eval_2d | 02fa11c6-b8f7-4148-8233-7ee44a144a39 | 0e7fd64e-4000-4af1-a966-7aea164cb251 |
| smart_router 五意图 | 0429e7d5-f8c3-4eb0-832b-5bdb8d0089de | d64ae348-334c-4b46-a335-46c34ba5c75b |

[initialize-student.py](../../../student-runtime/initialize-student.py)在容器内执行：管理员创建并启用普通用户，用户自行拥有三份PRIVATE业务Flow和专用调用Key；导入时替换为目标实例注册的可信组件模板，保留分支参数。流程记录于/app/langflow/.student-initialization.json，调用Key明文仅保存在模式600的/app/langflow/.student-api-key.json。两名应用用户均非超级用户，登录与专用Key读取自己的Smart Router均通过。

本地运行凭据目录.student-runtime-credentials/.env.student_001和.env.student_002；远端对应运行目录的.env。与数据库生成文件不同，新增应用登录密码和管理员密码为随机值，数据库测试密码仍按用户约定规则。文档不记录实际密钥。目录已加入.gitignore。初始化脚本以清单避免正常重跑时重复创建Flow，但不作为具备完整崩溃恢复的生产开通服务。

在本机自行读取普通用户登录信息（不要发送输出到聊天/日志）：

```bash
/home/zj/miniconda3/envs/luckyzj/bin/python - <<'PY'
from pathlib import Path
from dotenv import dotenv_values
root = Path('/home/zj/aigc/langflow-workflow/.student-runtime-credentials')
for sid in ('001', '002'):
    env = dotenv_values(root / ('.env.student_' + sid))
    print(env['STUDENT_LOGIN_USERNAME'], env['STUDENT_LOGIN_PASSWORD'])
PY
```

## 验收证据

- 两实例/health均200，Docker healthy。原Demo7860的/health仍ok。
- 容器内查询current_database/current_user分别为student_db_001/student_001及student_db_002/student_002；应用表已在PostgreSQL初始化，均2用户、29个Flow（含系统初始模板，不是29份业务交付）。
- teacher_rag各241片段，向量自距离0.0，学生对教师表INSERT/UPDATE/DELETE/TRUNCATE权限为false。
- 学生001的数据库凭据连接student_db_002被数据库权限拒绝；002反向同样拒绝。
- 使用自己的API Key访问另一个实例的Smart Router均返回403。
- 001 force-recreate后保留原用户/Flow/Key。使用原Key调用smart_router，输入“我想做海浪主题的耳饰，能给几个设计方向吗？”，返回200和非空设计建议。只做新环境一条部署冒烟，未重复五意图全题集。002完成导入与Key读取验证，本轮未运行模型请求。
- 001重建后再次确认独立数据库、教材只读及跨实例拒绝结果不变。002本轮未做重建验收，附件/浏览器人工操作亦未补验。
- 更新了三份JSON内嵌组件代码，使其与当前teacher_rag适配源码一致；本地语法和一致性检查通过。

## 尚待推进

教师源库PUBLIC CONNECT问题仍按上一轮结果待后端/运维处理；本轮未修改原Demo的连接规则，不能宣称完整源库隔离。旧17861/17862的SQLite历史与附件尚未迁移。生产注册事件和教师发布自动任务仍由后端实现。新容器为人工测试部署，不代表K8s已部署或课堂负载通过。

运维可使用本次新构建上下文；运行时按每生独立DSN注入。/app/langflow仍为附件、配置及私有初始化凭据持久化目录，应用数据库已在外部PostgreSQL。

## 用户复核与后续决定

用户确认旧17861/17862均为测试数据，无需迁移；移出迁移待办，本次没有删除旧容器、卷或数据。前文“尚未迁移”为历史状态，不再作为任务。

用户在student_001目录直接docker compose ps -a返回空列表。只读复核当前容器项目标签为langflow-student-001；直接运行默认按student_001目录名筛选，与创建时-p参数不同。显式指定项目后正常列出healthy容器：

```bash
cd /data/aigc/langflow/student-pg-20261216/student_001
docker compose -p langflow-student-001 ps -a
# 查看日志
docker compose -p langflow-student-001 logs --tail 100 langflow
```

002对应student_002目录及-p langflow-student-002；启动、日志、重建等操作均保持相同项目名。

用户两次verify均返回相同结果：各241条、teacher_read_only=true；changed=null/credential_file=null为检查操作预期。本次管理员只读检查pg_database.datacl，源库langflow存在PUBLIC默认CONNECT（ACL中的=c权限）；学生独立库已仅授对应角色连接。学生001/002在源库CONNECT均true，但public.enamel_rag_eval_v1的SELECT均false，即可以连接但不能读教师源表。source_database_connect_granted是has_database_privilege查询值，不是配置文件变量；如要限制连接需由管理账号调整数据库CONNECT授权或运维连接规则，当前未修改。

sync仅更新源public.enamel_rag_eval_v1对应的学生teacher_rag.enamel_rag_eval_v1内容：id/content/embedding，以及teacher_rag.sync_state校验版本、数量和时间。采用完整快照替换，源删除也反映到副本；不更新Flow、账号、聊天、个人文件，不重新生成向量。源表没变化时重复sync应changed=false，verify本身不执行同步。

## 阶段代码与文档归档

本阶段归档包括PostgreSQL-only镜像/启动检查、学生数据库人工开通与教材复制工具、teacher_rag组件及JSON适配、普通学生应用初始化工具、镜像部署Compose，以及运维/团队能力/实际部署记录。工作台账记录已完成项及边界。凭据目录不纳入Git。提交前完成Python语法、Flow JSON解析与内嵌源码一致性、学生标识和凭据文件保护、PostgreSQL启动检查与git diff --check；待提交文件经本次实际凭据匹配及常见token格式扫描通过。线上实测以本文前述记录为依据，不重复全量五意图验收。
