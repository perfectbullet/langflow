# Smart Router 五意图业务交付

目标环境为 230 服务器的独立 Langflow 1.13.5 实例，端口 17861。后端接入统一使用 `smart_router.flow.json`。问答和 2D 点评的独立模板可直接复跑和排查。

| 交付文件 | 用途 |
| --- | --- |
| `general_qa.flow.json`（历史文件） | 现有团队珐琅语料的检索、回答和教材出处 |
| `eval_2d.flow.json`（历史文件） | 上传图片后给出视觉观察、造型配色和加工可行性建议 |
| `smart_router.flow.json`（历史文件） | 统一入口，覆盖创意引导、提示词、工艺问答、2D 点评、3D 图片初审和 Else 澄清 |
| `EnamelDesignBranch`（历史文件） | 管理员加载的业务组件，直接使用容器注入的模型和语料配置 |
| `模板构建脚本`（历史文件） | 从运行实例读取注册组件模板，构建以上三份 JSON |

## 后端接入

1. 每个学生使用独立容器和状态卷。部署侧把业务组件放入 Compose 的只读组件目录，配置 Langflow 自身密钥、模型服务变量及 `ENAMEL_READONLY_DSN`，并按实际环境配置出口和已批准的模型地址。17861 的团队数据源使用只读账号连接现有珐琅表。
2. 导入所需模板，保存本实例返回的 Flow ID。后端用实例的 Langflow API Key 请求 `POST /api/v1/run/{flow_id}`。问答、创意和提示词使用 `input_value`、`output_type: chat` 以及独立的 `session_id`。
3. 图片先经 `POST /api/v2/files/` 上传，将返回的文件路径传给 `tweaks.ChatInput-Main.files`。后端由可信业务入口确定图片类型。调用 Router 时为文本加 `[IMAGE_2D]` 或 `[IMAGE_3D]` 前缀，原图仍从附件输入传到业务分支。独立 2D 模板可直接用普通点评问题及附件。
4. 从命中的 Chat Output 读取 `results.message.text` 或 `results.message.data.text`。当前业务分支返回 Markdown 文本；遇到缺图或 Else 时同样返回可读提示。保持每次只取一个实际输出。

图片请求示例：

```json
{
  "input_value": "[IMAGE_2D] 请点评这个吊坠的构图和配色。",
  "input_type": "chat",
  "output_type": "chat",
  "session_id": "由后端维护的学生会话标识",
  "tweaks": {
    "ChatInput-Main": {
      "files": ["上传接口返回的 path"]
    }
  }
}
```

3D 当前提供图片级风险初审。壁厚、支撑和打印结论依赖 CAD 或切片数据。真实作品、Meshy 指标接入、业务网关和独立标注集仍需联调。


请点评这个吊坠的构图和配色（本地附件 `image.png`）
## 17861 实测

从三份交付 JSON 重新导入并运行，11/11 通过，每次只返回一个真正执行的输出。独立问答验证带出处直接问答、口语改写与教材未覆盖。独立 2D 验证合成吊坠图和缺图提示。统一入口验证五个业务分支和 Else，2D 与 3D 都实际传到视觉节点。3D 测试使用无尺寸的合成示意图，Flow 提示用 CAD 测量壁厚。团队库可读 241 个片段，账号对珐琅表有 SELECT 权限，无 INSERT、UPDATE、DELETE 权限。

| 模板 | 实测画布 |
| --- | --- |
| `general_qa` | [17861 画布](http://192.168.100.230:17861/flow/36975722-7fea-4d41-87e3-b5732b7a4d9b) |
| `eval_2d` | [17861 画布](http://192.168.100.230:17861/flow/cbfb7de7-29f0-4bc3-a652-abbd35723df3) |
| `smart_router` | [17861 画布](http://192.168.100.230:17861/flow/24be90f0-26f1-4283-99da-9ca1f3b83676) |

逐条业务实测结果见本地附件 `2026-12-11-Smart-Router业务实测.jsonl`

合成样本验证的是流程与结果结构。教材出处的逐条精度、真实作品反馈的教学质量、学生角色的权限和浏览器操作仍待实地验收。


langflow的测试workflow的3d图片（本地附件 `image-2.png`）
