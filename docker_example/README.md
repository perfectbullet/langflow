# 使用 Docker 运行 Langflow

本目录使用 Docker Compose 部署 Langflow 和 PostgreSQL。下方先记录 230 的现状，再说明首次部署和常见维护操作。

## 230 当前部署

以下信息于 2026-12-24 从 230 的 Compose 和运行容器核对。

| 项目 | 当前值 |
| --- | --- |
| 服务器部署目录 | `/data/aigc/langflow/docker_example` |
| Langflow 入口 | [http://192.168.100.230:7860/](http://192.168.100.230:7860/) |
| Langflow 版本和镜像 | `1.14.1`，`langflow-native-kb:1.14.1-pgvector-pngfix-20261224` |
| 修复源码 | 分支 `fix/v1.14.1-attachment-extension`，提交 `956c345847f9af1bc14a0da7fde6e6fb0bff98a9` |
| PostgreSQL 镜像 | `langflow-postgres:16-trixie-pgvector` |
| PostgreSQL 地址 | Compose 内为 `postgres:5432`，内网为 `192.168.100.230:5432`，供 185 上的 Langflow 实例使用 |
| PostgreSQL 参数 | Compose 配置 `max_connections=2000` |
| 环境文件 | 服务器同目录的 `.env`，Langflow 通过 `env_file` 读取 |
| 持久卷 | `langflow-data` 挂到 `/app/langflow`，`langflow-postgres` 挂到 `/var/lib/postgresql/data` |

230 在官方 Langflow 1.14.1 镜像上增加 PGVector 依赖，并修复了 Playground 上传大写 `.PNG` 时的附件类型识别问题。回归验证了大写和小写 PNG 的模型输出，以及 PGVector 检索。

本地正式维护分支为 `project/v1.14.1`，基于 `v1.14.1` 加项目修复。Compose 的构建上下文为仓库根目录，Dockerfile 为 `docker_example/Dockerfile`，直接读取仓库 `src/` 中已提交的修复源码。后续修改、测试、提交均在该分支完成，每次交付记录源码提交与成品镜像 digest。

230 当前仍采用先前的精简构建上下文。后续同步新版本时，使用完整项目维护分支作为构建上下文，或在本地构建后发布 Harbor，由部署端拉取成品镜像。

后端可以从 Harbor 拉取已验收的 `linux/amd64` 镜像。固定 digest 的镜像引用如下：

```text
harbor.zenking.cc/edu/langflow@sha256:f735526c51460340a7a2ca2c6b9943955cb32dd89c0fa3ab7ecc15a76fc7d0f0
```

### 打包给后端自行构建

在本地执行以下命令，从已提交的 `project/v1.14.1` 分支打包 Dockerfile、Compose、README 和两份修复源码。更新代码或文档后，先提交再打包，`git archive` 使用分支的已提交内容。

```bash
mkdir -p /home/zj/aigc/langflow/dist

git -C /home/zj/aigc/langflow archive \
  --format=tar.gz \
  --prefix=langflow-pngfix/ \
  --output=/home/zj/aigc/langflow/dist/langflow-pngfix-20261224.tar.gz \
  project/v1.14.1 -- \
  docker_example/Dockerfile \
  docker_example/docker-compose.yml \
  src/backend/base/langflow/utils/schemas.py \
  src/lfx/src/lfx/utils/schemas.py

sha256sum /home/zj/aigc/langflow/dist/langflow-pngfix-20261224.tar.gz
```

将压缩包和校验值交给后端。后端在构建机器解压，进入包根目录后运行：

```bash
tar -xzf langflow-pngfix-20261224.tar.gz
cd langflow-pngfix

docker build \
  --build-arg SOURCE_REVISION=20261224-fix \
  -f docker_example/Dockerfile \
  -t harbor.zenking.cc/edu/langflow:1.14.1-pgvector-pngfix-20261224-rebuild \
  .
```

`SOURCE_REVISION` 对应本次修复提交，后续修复要更新为对应提交。最后的 `.` 指向包含 `src/` 的包根目录。后端构建后按下节登录 Harbor，并推送此次 `-rebuild` 标签，记录其实际 digest。附带 Compose 使用 230 的地址、挂载和网络配置，后端 K8s 部署沿用自己的运行参数。

### 推送镜像到 Harbor

在已经构建并验收镜像的 **230 服务器**上执行。使用对 `edu` 项目有推送权限的账号登录，密码在提示时输入。以下用当前版本为例，发布新版本时替换为新的标签。

```sh
tag='1.14.1-pgvector-pngfix-20261224'
local_image="langflow-native-kb:${tag}"
harbor_image="harbor.zenking.cc/edu/langflow:${tag}"

docker login harbor.zenking.cc &&
  docker tag "$local_image" "$harbor_image" &&
  docker push "$harbor_image"
```

推送成功后，将输出中的 `sha256:...` digest 连同镜像标签交给后端。部署时可用 `harbor.zenking.cc/edu/langflow@sha256:...` 固定镜像。临时登录用完后可执行 `docker logout harbor.zenking.cc`。

### 从本地同步、构建和重启 230

以下命令都在本地 Bash 终端执行。当前 Compose 的构建上下文为 `..`，因此远端源码放在 `/data/aigc/langflow/src/`，Dockerfile 和 Compose 放在 `/data/aigc/langflow/docker_example/`。这次补丁镜像的 COPY 输入只有以下两份源码。新增 COPY 文件时，将它们一起加入同步列表。

先核对本地分支及待部署改动，提交完成后更新 Compose 的 `SOURCE_REVISION` 为本次构建源码提交，并为发布镜像选择对应的新标签。

```bash
cd /home/zj/aigc/langflow
git branch --show-current
git status --short

rsync -av --relative \
  docker_example/docker-compose.yml \
  docker_example/Dockerfile \
  src/backend/base/langflow/utils/schemas.py \
  src/lfx/src/lfx/utils/schemas.py \
  zenking@192.168.100.230:/data/aigc/langflow/
```

同步后，在本地发起远程构建。使用 `&&` 确保构建成功后才更新容器。Langflow 重建期间会短时中断请求。

```bash
ssh zenking@192.168.100.230 '
  cd /data/aigc/langflow/docker_example &&
  docker compose config --quiet &&
  docker compose build langflow &&
  docker compose up -d --no-deps --no-build --force-recreate langflow &&
  docker compose ps
'
```

构建在 230 上执行，本地终端会显示进度。运行配置由 230 现有的 `.env` 提供。发布前保留上一版可用镜像，修复后的镜像通过测试再推送 Harbor。

需要另开终端观察启动日志或检查状态时，在本地执行：

```bash
ssh zenking@192.168.100.230 \
  'cd /data/aigc/langflow/docker_example && docker compose logs --tail=100 -f langflow'

ssh zenking@192.168.100.230 \
  'curl --retry 10 --retry-all-errors --retry-delay 2 --max-time 5 -fsS http://127.0.0.1:7860/health &&
   curl --max-time 5 -fsS http://127.0.0.1:7860/api/v1/version'
```

健康检查通过后，继续在 Playground 验证受影响的路径和 PGVector 回归，并记录镜像及源码版本。

### 230 日常操作

在 **230 服务器**执行。只更新 Langflow 服务时，PostgreSQL 保持运行。

```sh
cd /data/aigc/langflow/docker_example
docker compose config --quiet
docker compose build langflow
docker compose up -d --no-deps langflow
docker compose ps
curl -fsS http://127.0.0.1:7860/health
curl -fsS http://127.0.0.1:7860/api/v1/version
```

只修改模型配置时，更新服务器上的 `.env`，再执行 `docker compose up -d --no-deps --force-recreate langflow`。模型地址、API Key 和数据库连接串均由运行环境提供。`PGVECTOR_CONNECTION_STRING` 用于 Knowledge 的 pgvector 后端，原生 PGVector 工作流节点的连接由 Langflow Credential 配置。

## 首次部署

需要 Docker 和 Docker Compose。克隆仓库后进入示例目录：

```sh
git clone https://github.com/langflow-ai/langflow.git
cd langflow/docker_example
```

新建 `.env`，为 PostgreSQL 和 Langflow 管理员分别设置强密码。默认 Langflow 管理员用户名是 `langflow`。

```dotenv
LANGFLOW_SUPERUSER_PASSWORD='替换为管理员密码'
POSTGRES_PASSWORD='替换为数据库密码'
```

保留单引号可让 Compose 按字面读取 `$` 等字符。密码内的单引号用 `\'` 表示，最外层的引号不属于密码本身。若使用 230 的部署配置在其他机器启动，先按目标环境调整 PostgreSQL 的宿主机绑定地址、教师组件挂载和外部网络。

```sh
docker compose up -d
```

启动后，可访问 [http://localhost:7860/](http://localhost:7860/)。

## Compose 服务说明

### Langflow

`langflow` 服务监听 7860，并通过 Compose 网络连接 `postgres:5432`。启动命令读取原始 `POSTGRES_PASSWORD`，按 RFC 3986 对密码进行百分号编码后构造 `LANGFLOW_DATABASE_URL`。

- `POSTGRES_PASSWORD`：PostgreSQL 原始密码，写入 `.env` 时不做 URL 编码。
- `LANGFLOW_SUPERUSER_PASSWORD`：Langflow 初始管理员密码。
- `LANGFLOW_CONFIG_DIR`：日志、文件、监控数据和密钥的存放目录。当前由 `langflow-data` 卷持久化。

### PostgreSQL

`postgres` 服务通过 `POSTGRES_USER`、`POSTGRES_PASSWORD` 和 `POSTGRES_DB` 初始化账号与数据库。数据库文件由 `langflow-postgres` 卷持久化。Trixie 表示 Debian 13，固定这一基础版本可避免 `postgres:16` 标签变动时改变底层系统。宿主机是否能直接访问 5432 取决于 Compose 的端口映射。

### 从 Debian Bookworm 初始化的数据卷升级

早期示例使用 `postgres:16`，当时的基础系统是 Debian Bookworm（glibc 2.36）。切换到 Trixie（glibc 2.41）后，旧卷可能报告：

```text
WARNING: database "langflow" has a collation version mismatch
DETAIL: The database was created using collation version 2.36, but the operating system provides version 2.41.
```

遇到此警告时，安排维护窗口重建索引并刷新排序规则版本。新建数据卷无需执行：

```sh
docker compose exec postgres \
  psql -U langflow -d langflow \
  -c "REINDEX DATABASE langflow;" \
  -c "ALTER DATABASE langflow REFRESH COLLATION VERSION;"
```

## 更改现有 PostgreSQL 密码

`POSTGRES_PASSWORD` 只在首次初始化空数据目录时设定角色密码。已有 PostgreSQL 数据卷中的密码需要通过数据库修改。先确保 `.env` 中两个必需密码已配置，且数据库密码仍为当前有效值。Compose 在 `stop` 和 `exec` 时也会解析这些变量。

在维护窗口停止 Langflow 后，进入 psql：

```sh
docker compose stop langflow
docker compose exec postgres psql -U langflow -d langflow
```

如果使用 `pre.docker-compose.yml`，对相应命令加上 `-f pre.docker-compose.yml`：

```sh
docker compose -f pre.docker-compose.yml stop langflow
docker compose -f pre.docker-compose.yml exec postgres psql -U langflow -d langflow
```

在 psql 中用交互命令改密，按提示输入两次新密码并退出：

```text
langflow=# \password langflow
langflow=# \q
```

把 `.env` 中的 `POSTGRES_PASSWORD` 改为同一个原始值，再执行 `docker compose up -d`，或沿用对应的 `-f` 选项。Langflow 构造连接 URL 时会自动编码密码。

## 切换 Langflow 版本

直接拉取镜像的 Compose 配置可通过修改 `services.langflow.image` 切换版本，例如 `langflowai/langflow:1.0-alpha`。使用 230 的派生镜像构建配置时，先确认 Dockerfile 的基础镜像、组件依赖及补丁与目标版本对应，再更新镜像标签、重新构建并验收。


## 当前230服务器postgresql数据库配置
```
DATABASE_HOST=192.168.100.230
DATABASE_PORT=5432
DATABASE_USER=langflow
DATABASE_PASSWORD=awesomezjdsg
```