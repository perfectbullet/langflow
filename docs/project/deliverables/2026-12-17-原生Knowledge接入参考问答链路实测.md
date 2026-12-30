# 原生 Knowledge 接入参考问答链路实测

按用户指示只读参考230:7860的Flow 936b8a87-1a07-49b9-971b-8429011668b8，在teacher_001下新建测试问答Flow，不修改参考画布或已有纯检索Flow。

## 先复跑纯检索

5bd9e92b-d9e3-47ec-9bf2-e303386022ef、93bf220a-5878-4135-a626-66e69764eef8均返回200。分别使用AIdeation问题与图像编辑参考用途问题。完整结果保存在本机.native-rag-private（Git忽略），本次未重复入库。

## 替换方式

原参考画布通用问答分支为EnamelPGVector→Parser→Prompt-General→LLM-General→Output-General。新Flow复用其问答提示词、模型选择及回答原则，召回节点替换为原生Knowledge(Retrieve)，采用当前实例原生ParserComponent与Prompt Template模板。问题同时传给Knowledge.search_query和Prompt.user_input，解析结果传给Prompt.rag_context，模型结果传Chat Output。

补充了引用规则：仅引用实际source_document文档名或其他真实来源字段，不编造KB-XXX占位编号或页码。Prompt Template组件当前目录标识与旧Prompt不同，已按当前可信原生模板调整；模型Key引用教师自己的私有全局变量，不导出真实值。

## 新问答Flow

| 知识库 | Flow地址 | 验证问题/结果 |
| --- | --- | --- |
| 首饰设计 | http://192.168.100.230:7860/flow/ace403f4-3d12-44f7-876b-ef20a758719f | 问AIdeation及生成图是否可直接制造；返回200、非空回答，引用fall-2024-artificial-intelligence-in-jewelry-design.pdf |
| AIGC 3D 打印 | http://192.168.100.230:7860/flow/2fa40a0a-af6e-4eb1-9f6b-eda7ca022afb | 问参考图用途和保留细节；返回200、非空回答，引用guides-image-prompting.md |

六个节点均原生：ChatInput、Knowledge、ParserComponent、Prompt Template、LanguageModelComponent、ChatOutput。模型沿用参考画布OpenAI Compatible的deepseek-ai/DeepSeek-V4-Flash选择，实际通过教师私有供应商变量调用。没有创建适配组件、修改学生实例、改表或复制数据。

本轮确认“原生召回→上下文→提示词→模型回答”链路可行，不代表五意图参考画布已全部替换，也不是教学质量/全部引用准确性验收。当前只有教师身份下的两个库分别检索，不是教师多库与个人知识库的融合检索。资料中的时效性信息仍按原文版本理解，不将2024文章中的模型发展判断当作已验证的当前事实。

## 文件与下一步

[native-rag/build_qa_flows.py](../../../native-rag/build_qa_flows.py)创建工具；[run_qa_checks.py](../../../native-rag/run_qa_checks.py)执行检查；同目录jewelry_design_native_qa.flow.json、aigc_3d_printing_native_qa.flow.json为导出，不含实际凭据。导入其他账号前需先准备其原生知识库和私有模型变量，不能仅复制教师Flow就访问教师库。

用户可以先在这两条新画布体验问答。确认结构后，再按相同方式替换五意图中需要的召回节点，同时单独处理教师库选择、学生副本与个人库，保留原画布到用户决定清理为止。
