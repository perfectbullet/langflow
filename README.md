<!-- markdownlint-disable MD030 -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/static/img/langflow-logo-color-blue-bg.svg">
  <img src="./docs/static/img/langflow-logo-color-black-solid.svg" alt="Langflow logo">
</picture>

[![Release Notes](https://img.shields.io/github/release/langflow-ai/langflow?style=flat-square)](https://github.com/langflow-ai/langflow/releases)
[![PyPI - License](https://img.shields.io/badge/license-MIT-orange)](https://opensource.org/licenses/MIT)
[![PyPI - Downloads](https://img.shields.io/pypi/dm/langflow?style=flat-square)](https://pypistats.org/packages/langflow)
[![Twitter](https://img.shields.io/twitter/url/https/twitter.com/langflow-ai.svg?style=social&label=Follow%20%40Langflow)](https://twitter.com/langflow_ai)
[![YouTube Channel](https://img.shields.io/badge/Subscribe-red?logo=youtube&logoColor=white)](https://www.youtube.com/@Langflow)
[![Discord Server](https://img.shields.io/discord/1116803230643527710?logo=discord&style=social&label=Join)](https://discord.gg/EqksyE2EX9)
[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/langflow-ai/langflow)

[Langflow](https://langflow.org) 是构建和部署 AI 智能体与工作流的平台。开发者可以在画布上编排流程，通过内置 API 和 MCP 服务将工作流作为工具接入不同技术栈的应用。平台支持主流大语言模型、向量数据库和丰富的 AI 工具。

## ✨ 主要功能

- 在可视化画布上快速搭建和迭代工作流。
- 阅读源码，用 Python 定制组件。
- 在交互式 Playground 中逐步测试和调整流程。
- 编排多个智能体，管理对话并检索资料。
- 将工作流部署为 API，或导出 JSON 供 Python 应用使用。
- 部署 MCP 服务，让客户端调用工作流工具。
- 通过 LangSmith、LangFuse 等集成观察运行情况。
- 提供企业级安全和扩展能力。

## 230 实训环境脚本

以下命令在项目根目录执行。使用 uv 的 `--no-sync` 直接运行现有环境。三个脚本都连接 230 的 Langflow 实例，通过账号密码登录。环境文件仅在本地保存。

### 列出工作流

[langflow_flows.py](scripts/langflow_flows.py) 打印当前账号可见的工作流 ID 和名称。`.env-zj` 提供 `LANGFLOW_USER` 和 `LANGFLOW_USER_PASSWORD`，缺少时脚本会提示输入。

```bash
uv run --no-sync --env-file ./.env-zj python scripts/langflow_flows.py
```

### 运行和调试工作流

[langflow_run.py](scripts/langflow_run.py) 使用同一份账号配置，按脚本内的四个别名调用对应画布。默认流式输出，图片评审会先上传指定图片。

```bash
# 创意引导
uv run --no-sync --env-file ./.env-zj python scripts/langflow_run.py idea

# 提示词写作
uv run --no-sync --env-file ./.env-zj python scripts/langflow_run.py prompt

# 2D 设计稿评审
uv run --no-sync --env-file ./.env-zj python scripts/langflow_run.py 2d --image data/langflow-test-images/EV01.jpg

# 3D 工艺评审
uv run --no-sync --env-file ./.env-zj python scripts/langflow_run.py 3d --image data/langflow-test-images/EV02.jpg
```

用 `--text` 指定问题，用 `--no-stream` 等待完整结果。每次运行默认创建新会话。启动时打印的 `flow_id` 标识画布，`session_id` 标识对话。多轮对话请在同一账号、同一画布下复用会话 ID。当前四条实训画布通过 Message History 读取最近 6 条消息。

```bash
uv run --no-sync --env-file ./.env-zj python scripts/langflow_run.py prompt --text "写一款磨砂银月牙吊坠的文生图提示词。"
read -r -p "粘贴上一轮的 session_id 并回车 " session_id
uv run --no-sync --env-file ./.env-zj python scripts/langflow_run.py prompt --session-id "$session_id" --text "改成胸针，保留原材质。" --no-stream
```

### 管理用户

[langflow_users.py](scripts/langflow_users.py) 使用管理员 `langflow` 登录，从 `docker_example/.env` 读取 `LANGFLOW_SUPERUSER_PASSWORD`。新用户密码由终端交互输入。先用 `list` 查看用户名、ID、启用状态和超级用户标记。

```bash
uv run --no-sync --env-file docker_example/.env python scripts/langflow_users.py list
```

以下是独立示例，按需选择。创建时加 `--enable` 可立即启用。提升权限前先核对列表中的 ID，`promote` 要求账号已启用，并授予整个实例的超级用户权限。

```bash
# 创建普通用户
uv run --no-sync --env-file docker_example/.env python scripts/langflow_users.py create student01

# 启用已有用户
uv run --no-sync --env-file docker_example/.env python scripts/langflow_users.py enable student01

# 创建并启用另一个用户
uv run --no-sync --env-file docker_example/.env python scripts/langflow_users.py create student02 --enable

# 将已启用的指定账号提升为超级用户
read -r -p "输入目标用户名 " target_user
read -r -p "输入该用户的 ID " target_id
uv run --no-sync --env-file docker_example/.env python scripts/langflow_users.py promote "$target_user" --expected-id "$target_id"
```

## 🖥️ Langflow 桌面版

桌面版内置全部依赖，支持 Windows 和 macOS，无需手动配置 Python 环境。

[下载 Langflow 桌面版](https://www.langflow.org/desktop)

## ⚡ 快速开始

### 本地安装（推荐）

需要 Python 3.11 至 3.14，推荐使用 [uv](https://docs.astral.sh/uv/getting-started/installation/) 管理依赖。

在新目录中安装最新版 Langflow。

```shell
uv venv
uv pip install --index-url https://pypi.tuna.tsinghua.edu.cn/simple langflow -U
```

[Python 包安装与运行指南](https://docs.langflow.org/get-started-installation#install-and-run-the-langflow-oss-python-package)

#### 启动

官方发行包和带版本标签的源码归档默认关闭自动登录。启动前设置 `LANGFLOW_SUPERUSER_PASSWORD`，使用 `langflow` 或自行设置的 `LANGFLOW_SUPERUSER` 用户名登录。开发分支默认保留自动登录。[认证配置](https://docs.langflow.org/api-keys-and-authentication#start-a-langflow-server-with-authentication-enabled)

```shell
uv run langflow run
```

打开 http://127.0.0.1:7860 即可开始构建工作流。

## 📦 其他安装方式

### 从源码运行

克隆仓库后，在仓库根目录执行以下命令。[开发说明](./DEVELOPMENT.md)

```shell
make run_cli
```

### Docker

在 Bash 中设置管理员密码并启动容器。

```shell
read -rsp "Langflow 管理员密码 " LANGFLOW_SUPERUSER_PASSWORD
echo
export LANGFLOW_SUPERUSER_PASSWORD
docker run -p 7860:7860 -e LANGFLOW_SUPERUSER_PASSWORD langflowai/langflow:latest
```

官方 Docker 镜像默认要求认证。访问 http://localhost:7860/，使用 `langflow` 和刚才输入的密码登录。已有自动登录部署请先阅读[升级说明](https://docs.langflow.org/api-keys-and-authentication#upgrade-from-auto-login)。更多配置见 [Docker 部署指南](https://docs.langflow.org/deployment-docker)。

## 🛡️ 安全

详见[安全政策](./SECURITY.md)。

## 🚀 部署

Langflow 完全开源，支持主流云平台。[部署指南](https://docs.langflow.org/deployment-overview) · [本项目部署说明](./docker_example/README.md)

## ⭐ 关注更新

在 GitHub 上为 Langflow 加星，及时了解新版本。

![为 Langflow 加星](https://github.com/user-attachments/assets/03168b17-a11d-4b2a-b0f7-c1cce69e5a2c)

## 👋 参与贡献

欢迎各个经验阶段的开发者参与。请先阅读[贡献指南](./CONTRIBUTING.md)。

---

[![星标历史](https://api.star-history.com/svg?repos=langflow-ai/langflow&type=Timeline)](https://star-history.com/#langflow-ai/langflow&Date)

## ❤️ 贡献者

[![Langflow 贡献者](https://contrib.rocks/image?repo=langflow-ai/langflow)](https://github.com/langflow-ai/langflow/graphs/contributors)
