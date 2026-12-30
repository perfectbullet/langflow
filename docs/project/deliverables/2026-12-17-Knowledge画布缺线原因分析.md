# Knowledge画布缺线原因分析

只读检查，无Flow、源码或部署修改。

| Flow | 本地生成边数 | 当前服务器保存边数 |
| --- | --- | --- |
| 首饰设计纯检索5bd9e92b… | 3 | 1 |
| AIGC纯检索93bf220a… | 3 | 1 |
| 首饰设计问答ace403f4… | 6 | 5 |
| AIGC问答2fa40a0a… | 6 | 6 |

所以不仅是画布没画出来：三条Flow保存的边已减少，另一条保留六边但端口状态存在同样问题。不能凭边数完整认定浏览器刷新后仍有效。

## 两个确定的不一致

纯检索生成工具直接把Knowledge默认Ingest模板的mode.value写成Retrieve，虽然裁剪输出为retrieve_data，却未把search_query.show从false改true。前端reactflowUtils.ts的filterHiddenFieldsEdges明确删除指向show=false字段的边。这能解释ChatInput→Knowledge缺失；API执行并不受同样的画布可见性清理规则约束。

线上四条Knowledge节点均存在两个输出：dataframe_output selected=JSON、retrieve_data selected=null。引用Knowledge.retrieve_data的边则声明Table。前端cleanEdges的outputByFallback要求输出带selected或只有一个非group输出，检索输出selected为空时无法作为有效输出候选；若再回退到入库输出，端口名称或类型不匹配则删边。这与Knowledge→Parser缺失吻合。

问答生成工具复用了当时线上纯检索节点，所以继承第二项问题。纯检索的search_query目前已show=true，并不能证明最初生成时正确；本地导出仍能看到show=false。

## 尚未完全定位的环节

镜像内实际Knowledge类outputs默认retrieve_data.selected=Table；update_frontend_node也已包含模式输出和输入可见性重同步。故不能简单归因“镜像完全没有相关修复”。线上保存的retrieve_data.selected=null、两输出并存，与该类预期刷新结果不一致，还需追踪浏览器组件刷新请求、返回值及前端清理顺序/实际打包代码，确定为何规范化状态没有被保留。本轮未进行浏览器自动化复现，不把推断写成已证明的用户操作过程。

此前API能返回真实召回和答案不等于当前缺线版本仍具有同样链路；当前HTTP200也不证明Knowledge参与。验收应同时包含首次打开、组件刷新、保存、重载后边数与端口保持，以及新的问答请求确认有召回。

## 修复方向（未执行）

生成工具应通过组件模式更新机制产生完整Retrieve节点，而非仅改mode字符串；明确search_query.show=true、retrieve_data作为唯一当前输出且selected=Table，连线与节点字段一致。问答Flow从规范节点重建召回相关边。然后在浏览器开/保存/刷新复验，必要时再改前端/组件刷新代码。不能只PATCH丢失的边而不处理元数据，也不能仅再跑API当作修复完成。

## 已修复与浏览器验收

用户授权修复后新增native-rag/knowledge_node.py，调用原生/custom_component/update的mode更新机制，完整同步Retrieve输入可见性与输出，并设置节点selected_output=retrieve_data。目标接口直接返回节点而非data包裹，工具已适配。修正build_flows.py与build_qa_flows.py，新建repair_retrieval_flows.py备份线上旧JSON到Git忽略的私有目录后修复四条Flow，保留原Flow ID。没有修改Langflow上游源码、数据库内容、知识库、模型密钥或重启服务。

实际Chromium登录teacher_001，逐条打开画布，DOM中两纯检索各3条边、两问答各6条边；轻微移动Knowledge节点并保存，每条捕获PATCH200；刷新后仍分别3/3/6/6。浏览器脚本见native-rag/check_canvas.py，当前运行依赖装在/tmp/langflow-browser-tools（清华镜像），不修改luckyzj原依赖。

随后只读检查服务器保存值：四条search_query.show=true，retrieve_data.selected=Table，selected_output=retrieve_data，边数3/3/6/6。纯检索节点在浏览器保存后可同时保留两模式输出声明，但当前选择和检索输出类型正确，不能把“双输出声明”本身当成故障；真正关键是当前有效输出、selected值、输入可见性与边一致。

最后两条问答各复跑一次，均HTTP200、非空回答并出现对应PDF/Markdown文档名。原参考画布和两份知识库内容未修改。本次已补齐画布打开/保存/刷新与实际问答验收，不仅是API写回边。用户已开页面需刷新后再编辑，避免旧页面状态覆盖新结构。
