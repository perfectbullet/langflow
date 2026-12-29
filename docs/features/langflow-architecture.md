# Langflow 项目架构速览

基于 `project/v1.14.1` · 源码 `bcedff2166`

**画布定义流程，FastAPI 管理流程，LFX 执行流程。** 三者通过同一份 Flow 定义衔接。节点描述组件及其参数，连线指定上游输出接到哪个下游输入。

## 模块分工

| 模块 | 职责 | 源码入口 |
| --- | --- | --- |
| 前端 | React + TypeScript 绘制画布，Zustand 管理节点、连线和运行状态 | [flowStore.ts](../../src/frontend/src/stores/flowStore.ts) |
| 平台 API | FastAPI 接收保存、调试和运行请求，检查用户访问权限 | [api/router.py](../../src/backend/base/langflow/api/router.py) |
| 平台服务 | 管理数据库、文件存储、缓存和执行追踪 | [services/](../../src/backend/base/langflow/services/) |
| LFX 执行引擎 | 从 Flow 定义构图，按依赖调度节点，收集输出 | [Graph](../../src/lfx/src/lfx/graph/graph/base.py) |
| 组件 | 实现模型调用、检索、输入输出等节点能力 | [内置组件](../../src/lfx/src/lfx/components/) · [独立集成包](../../src/bundles/) |

Python 包依赖方向为 `langflow → langflow-base → lfx`。完整发行包还包含集成包。LFX 也能通过 `lfx run` 独立执行流程。

## 一个 Flow 如何运行

**保存**　画布通过 [flows.py](../../src/backend/base/langflow/api/v1/flows.py) 保存流程。[Flow.data](../../src/backend/base/langflow/services/database/models/flow/model.py) 以 JSON 存储节点、连线和配置。

**画布调试**　前端调用 `POST /api/v1/build/{flow_id}/flow`，可通过 `GET /api/v1/build/{job_id}/events` 获取节点执行进度和错误。入口见 [chat.py](../../src/backend/base/langflow/api/v1/chat.py)。

**业务调用**　外部系统调用 `POST /api/v1/run/{flow_id_or_name}`。[endpoints.py](../../src/backend/base/langflow/api/v1/endpoints.py) 按 ID 或端点名读取流程，应用本次请求的参数覆盖项 `tweaks`，再由 `Graph.from_payload` 构图，交给 LFX 执行并返回结果或事件流。

排查画布与业务调用结果不一致时，先对照已保存的 Flow、请求输入和 `tweaks`。若两边都在同一节点失败，优先检查该组件的输入和输出方法。
