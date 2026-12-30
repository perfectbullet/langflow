# PGVector RAG 改造验收

230 实际 Compose 目录为 `/data/aigc/langflow/docker_example`。Langflow 1.13.5 运行在端口 7860。原镜像已有 Knowledge 的 pgvector 依赖，工作流组件目录没有 PGVector。以原镜像为基础，用清华镜像安装 `lfx-bundles[pgvector]==1.2.13`，构建 `langflow-native-kb:1.13.5-pgvector-flow`。应用后实测组件目录出现官方 PGVector。只重建 Langflow，现有 PostgreSQL 与 vector 扩展继续使用。连接器允许列表加入现有数据库主机 `192.168.100.230`，其余校验保持启用。

基于原 Hybrid Search RAG 建立同项目独立测试副本 `d032e51c-7b43-4bee-bebb-063fbca8e6af`。保留 Read File、Split Text、Chat Input、Parser、Chat Output。新增两个官方 PGVector 节点，移除模板的 Astra DB 和关键词 Agent。两端复用 SiliconFlow 的同一个 Embedding Model，模型为 `BAAI/bge-m3`，保留原生 1024 维。显式指定 dimensions 时供应商返回 400，因此使用模型原生维数并由数据库核验。数据库 DSN 通过 Langflow Credential 引用，模型沿用现有凭据配置。

两个节点只使用独立 Collection `pgvector_bge_m3_test`，没有复用教师知识库。Split Text 开启 Clean Output，避免文件节点的 Properties 元数据无法序列化为 PGVector 的 JSON。此测试只存正文。

上传虚构样本 `pgvector-bge-m3-test.txt`，通过构建接口运行至入库节点。SQL 复核初次成功写入为一条 1024 维向量。重复构建后集合内有两条测试向量，均为 1024 维，当前没有去重。平时用入库 PGVector 节点单独运行一次即可。

浏览器验收发现原先连接的是 PGVector 的 Table 端口，重新打开画布时该连线被清理。切换为画布上显示的 Search Results（JSON）端口后，在真实 Playground 提问“珠宝吊坠项目的验收编号是多少？”，聊天界面成功出现样本标记 `TEST-4cdce5a0c9`。原工作流保持原样。
