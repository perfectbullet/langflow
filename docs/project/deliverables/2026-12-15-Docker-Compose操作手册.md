# 本项目 Docker Compose 操作手册

Compose 用于 230 的开发验收。最终交付运维的构建入口为 [Dockerfile](../../../student-runtime/Dockerfile)，运维在 K8s 配置运行参数、网络与持久卷。当前 Dockerfile 通过 COPY 引入 enamel 组件与 flows 模板，构建时需同时取得这些源文件。运维可拉取包含它们的仓库目录，再指定 Dockerfile 构建。

## 当前环境

| 用途 | 实例 |
| --- | --- |
| 原始 Demo | 230:7860，项目目录 /data/aigc/langflow/docker_example |
| 早期学生试点 | 230:17861，/data/aigc/langflow/student-runtime-pilot |
| 构建镜像验收 | 230:17862，项目 langflow-build-test，目录 /data/aigc/langflow-build-20261215 |
| 17862 持久卷 | langflow-build-test_student_state，挂载到 /app/langflow |
| 应用数据库 | sqlite:////app/langflow/langflow.db，由 LANGFLOW_DATABASE_URL 明确指定 |
| 团队向量库 | 现有 PostgreSQL/pgvector，ENAMEL_READONLY_DSN 指定连接和只读账号 |

## 每次登录 230 后的准备

以下在同一个 Xshell 会话中执行。导出的 STUDENT_* 覆盖试点 .env 中的 17861 配置。

```bash
cd /data/aigc/langflow-build-20261215
export STUDENT_IMAGE=langflow-jewelry:2026-12-15
export STUDENT_BIND_IP=192.168.100.230
export STUDENT_PORT=17862

lfcompose() {
  docker compose \
    -p langflow-build-test \
    --env-file /data/aigc/langflow/student-runtime-pilot/.env \
    -f /data/aigc/langflow-build-20261215/compose.yml \
    "$@"
}
```

## 构建与启动

```bash
docker build -t langflow-jewelry:2026-12-15 .
lfcompose config --quiet
lfcompose up -d
lfcompose ps
```

需要用镜像源时，使用相同摘要覆盖基础镜像：

```bash
docker build   --build-arg BASE_IMAGE=docker.m.daocloud.io/langflowai/langflow@sha256:9d27b8a0020b9220185abf1d521213616d0aef8fae6cc79dafbcd0fa93fead9e   -t langflow-jewelry:2026-12-15 .
```

更新 Dockerfile 或组件后重新构建，再执行 force-recreate。生产交接镜像使用新标签并登记摘要，回退使用原标签/摘要和对应的数据备份。

## 状态、日志与访问

```bash
lfcompose ps
lfcompose logs --tail 100 langflow
lfcompose logs --tail 100 -f langflow
curl -fsS --max-time 10 http://192.168.100.230:17862/health
curl -fsS --max-time 10 http://192.168.100.230:17862/api/v1/version
```

日志跟随时 Ctrl+C 结束查看。网页登录 http://192.168.100.230:17862/，账号 runtime_admin，密码来自部署配置。API Key 在该实例中创建，后端按实例保存。

## 停启与重建

```bash
lfcompose stop langflow
lfcompose start langflow
```

修改运行变量或镜像后：

```bash
lfcompose up -d --force-recreate langflow
```

停止并移除项目容器/网络，保留命名卷：

```bash
lfcompose down
lfcompose up -d
```

使用 down 前确认项目名为 langflow-build-test。down 的 -v 参数会移除命名卷，清理测试数据需明确决定后再执行。容器重建保留 /app/langflow 卷、数据库路径和原 LANGFLOW_SECRET_KEY。只配置 LANGFLOW_CONFIG_DIR 曾导致数据库留在镜像安装目录，现已修正。

## 团队数据库连通

读取配置中的数据库主机并检查查询：

```bash
docker exec -i langflow-build-test-langflow-1 python - <<'PYTHON'
import os
import socket
from urllib.parse import urlparse
import psycopg

db = urlparse(os.environ["ENAMEL_READONLY_DSN"])
print("数据库主机", db.hostname, "解析", socket.gethostbyname(db.hostname))
with psycopg.connect(os.environ["ENAMEL_READONLY_DSN"], connect_timeout=5) as conn:
    print("片段数", conn.execute("SELECT count(*) FROM enamel_rag_eval_v1").fetchone()[0])
PYTHON
```

现有连接使用 enamel-team-db 别名。若新建网络后无法解析，先查看数据库容器的网络：

```bash
docker inspect docker_example-postgres-1 --format '{{json .NetworkSettings.Networks}}'
```

确认尚未连接 langflow-build-test_default 时：

```bash
docker network connect --alias enamel-team-db   langflow-build-test_default docker_example-postgres-1
```

down/up 或数据库容器重建后需重新检查此临时网络连接。K8s 由运维提供数据库 Service 地址并配置网络访问。

## 卷与备份

```bash
docker volume inspect langflow-build-test_student_state
docker inspect langflow-build-test-langflow-1 --format '{{json .Mounts}}'
```

需要文件级备份时，先 stop，让运维对该命名卷做快照或备份，再 start。备份应覆盖 SQLite、上传文件和相应加密密钥，密钥通过凭据渠道保存。恢复和迁移在独立实例上验证。

## 交付运维前

- Dockerfile 已显式设置 SQLite 持久化路径，需重新构建最新版本并登记镜像摘要。
- 当前 Compose 将宿主 enamel 目录覆盖到镜像组件目录。交付验证时移除此组件 bind mount，保留 /app/langflow 卷，确认使用镜像内代码可以启动和加载组件。
- Flow 及业务逻辑沿用已有验收，部署检查关注配置、存储和恢复。附件持久性、K8s PVC 与用户权限由目标环境验收。
