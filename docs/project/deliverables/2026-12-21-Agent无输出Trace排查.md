# Agent无输出Trace排查

## 后续修复与一次验证

用户授权修复后，读取当前Flow发现OpenAI节点model_name=deepseek-flash，api_key引用DEEPSEEK_API_KEY，但openai_api_base为空、load_from_db=false；组件源码会回退默认OpenAI端点，与DeepSeek Key不配套。已仅补为公开地址https://api.deepseek.com，保留Agent、模型Key和连线；修改前快照位于私有目录agent-before-fix.json。

以原学生调用Key执行一次完整Flow短问答（session=agent-deepseek-endpoint-fix-20261221），HTTP200，有非空中文资料主题回答。证明修复后的知识检索→Prompt→Agent/DeepSeek→输出链路可完成。本轮未重启、更换Agent或改供应商设置。原system取消的精确触发方仍未确认，不能把端点错误等同于已证明唯一取消原因；浏览器流式取消路径尚未单独复验。

用户指定Trace f9aa6aa1-1dee-4bcf-aa95-d2bc9306b7fb，位于17863的Flow fae4502a-b8a0-4d95-bec2-cda81b271349。只读获取详情和对应容器日志，未修改配置或重跑模型。

Trace：status=ok、耗时65827ms，Chat Input/OpenAI/Knowledge/Parser/Prompt/Agent及子Chain均标ok，但Agent.outputs和Trace.output均为None。因此不能仅凭状态断言成功回答。

日志确认：北京时间2026-12-21 10:05:59任务开始，10:07:05记录Build cancelled、Job ... was cancelled by system。该次没有完整输出与任务被取消一致；当前证据不含401/模型不存在/数据库失败等明确错误。

取消的触发方尚未确认，不能直接认定是用户点击停止、浏览器断开、网关超时或供应商超时。下一步应核对取消请求/客户端连接和任务取消路径，而不是无证据修改模型ID或Key。

10:06:00另有Missing required keys ('text', 'sender') in Message, defaulting to HumanMessage警告，尚无证据证明它触发取消；不与主结论混为因果。

同Flow最近4条Trace均标ok，不代表每次都有最终输出。原始记录保存在私有目录，不把原始模型对象/凭据输出到文档。
