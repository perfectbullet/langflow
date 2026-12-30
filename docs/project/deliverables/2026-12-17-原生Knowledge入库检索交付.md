# 原生 Knowledge 入库与检索交付

2026-12-17，按用户“原生优先、不保留自建表作为前提、不新增适配组件”的要求实施。原生Flow全部使用当前7860目录中的标准节点，不调用teacher-runtime入库自定义组件。本次没有执行删除旧表。

## 实例、节点与结果

普通账号teacher_001，原Demo入口230:7860。入库画布Read File→Split Text→Knowledge(Ingest)→Parser(Stringify)→Chat Output。检索画布Chat Input→Knowledge(Retrieve)→Parser(Stringify)→Chat Output，目前返回知识片段供查看，还没有连接LLM生成自然语言答案。

| 知识库 | 原生登记ID | 入库Flow | 检索Flow | 实际向量数 |
| --- | --- | --- | --- | --- |
| 首饰设计（jewelry_design_native） | 693e9281-28af-424c-ab84-24cb8e43ec73 | 7e3a29f5-d868-41f9-9601-fef93abd4955 | 5bd9e92b-d9e3-47ec-9bf2-e303386022ef | 78 |
| AIGC 3D 打印（aigc_3d_printing_native） | 2385e54a-620c-47f5-80c5-156887a0725f | f94e7103-ddb6-4ff4-bd06-9008dbbd3b29 | 93bf220a-5878-4135-a626-66e69764eef8 | 137 |

画布地址为http://192.168.100.230:7860/flow/<Flow ID>。原生API的name显示为空格分隔，dir_name保持上述下划线标识；入库节点选择规范dir_name。使用用户提供的PDF和Markdown，BAAI/bge-m3、1024维，Split Text 800字符、100重叠，Knowledge chunk_size1000。Markdown输入140行片段，首次创建137、跳过3；PDF创建78。与旧自定义组件片段数不同是解析和分段规则不同，不是直接复制旧向量表。

重复执行PDF新增0、跳过78，Markdown新增0、跳过140。两条检索Flow均200且有结果，验证词为AIdeation/图像参考用途。只验证最小入库及检索，不代表引用精度、历史发布、文档更新删除或学生副本方案完成。native metadata写入source_document和knowledge_base_label，文件节点自动提供的信息以实际结果为准，尚未证明页码等于旧自定义组件粒度。Markdown的网页包装/重复章节仍需资料清洗，不能把不重复写同一片段等同于语义重复全部清理。

## 外部 PostgreSQL 与依赖

最初原生创建返回422，缺少Python pgvector依赖。通过[native-rag/Dockerfile](../../../native-rag/Dockerfile)在同一固定Langflow基础摘要上安装pgvector==0.4.1，使用清华PyPI镜像；镜像langflow-native-kb:2026-12-17，构建目录/data/aigc/langflow/native-kb-build。镜像索引摘要sha256:a4f24cd4817150eedccdf3fc62d4b7a0516d235021a950315a0f10ca5ad9e7e9。

原Demo应用库仍为外部langflow库。原生向量库通过PGVECTOR_CONNECTION_STRING配置，实际写入同服务langflow库的独立native_teacher schema；已读查表lf_eb944d008ab9521ac4cdf68c（78）、lf_731272b42d267b5b013910c9（137）。后端自行按owner和知识库生成lf_*表，不再使用teacher_kb自建表。

沿用限定角色teacher_kb_writer，新增native_teacher schema所有权以允许原生创建向量表。其密码未打入镜像：服务器docker_example/.native-kb.env（600）由Compose服务env_file注入，DSN含search_path=native_teacher,public。教师账号私有变量OPENAI_COMPATIBLE_BASE_URL和OPENAI_COMPATIBLE_API_KEY保存供应商配置；先地址后Key，避免无地址时模型发现失败。

原Demo覆盖文件备份后增加env_file并改为新镜像，仅重建应用容器；未重建数据库或学生容器。末次7860/17863/17864健康检查均200。旧可信组件只读挂载仍存在，但原生四条Flow不依赖它。后续运维需要获知新原生依赖镜像及PGVECTOR_CONNECTION_STRING参数，学生已有镜像未因此自动更新。

## 导出与工具

[native-rag](../../../native-rag/)包含四份.flow.json及配置/创建/执行辅助脚本。导出清空实例文件路径，不含DSN或模型Key；重新导入时须先创建相应原生知识库、配置模型凭据、重新上传文件。创建脚本依赖本次本机私有状态，仅用于人工试点，不是通用生产开通器。私有状态位于.native-rag-private和.teacher-runtime-credentials，均被Git忽略。

已有学生001/002仍读取旧teacher_rag副本，本轮没有改变其读取方式；原生源登记、集合路由和只读学生副本仍需后端/AI后续实现，不能声称原生教师资料已同步到学生。

## 提醒用户手动删除旧自建表

按用户要求仅提供命令，不替用户执行。下列命令只针对本轮旧自定义入库结构teacher_kb，不删除原生native_teacher、原Demo的public应用表、珐琅源表或任何学生库。删除后两条旧自定义入库Flow不可再用；使用本文件中的四条原生Flow。

在230的Xshell执行：

```bash
docker exec -i docker_example-postgres-1 \
  psql -U langflow -d langflow -X -v ON_ERROR_STOP=1 <<'SQL'
BEGIN;
DROP TABLE IF EXISTS teacher_kb.chunks;
DROP TABLE IF EXISTS teacher_kb.documents;
DROP TABLE IF EXISTS teacher_kb.knowledge_bases;
DROP SCHEMA IF EXISTS teacher_kb;
COMMIT;
SQL
```

刻意不使用CASCADE；若有计划外依赖或其他对象，将失败并回滚，用户可提供错误后再分析。不删除teacher_kb_writer角色：原生native_teacher仍使用它。不要删除.native-kb.env或其DSN，否则原生Knowledge失去数据库连接。
