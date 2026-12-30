# Knowledge最小镜像构建交付

用户要求仅准备本地Dockerfile、compose.yml及命令，由用户自行在230构建和启动。本轮没有操作服务器。

本地独立目录：[student-runtime/native-knowledge](../../../student-runtime/native-knowledge/README.md)。使用官方固定摘要镜像，只有pgvector==0.4.1依赖安装（清华源），不COPY本地业务代码；新镜像标签langflow-native-kb:2026-12-18。

独立compose.yml代替230学生001目录的原Compose；不用旧的两层覆盖文件。复用.env的学生PG连接、模型凭据和稳定加密密钥；PGVECTOR_CONNECTION_STRING显式映射学生应用DSN；复用外部卷langflow-student-001_student_state，保持项目名langflow-student-001和端口17863。不自动删除知识库或应用数据。

[README](../../../student-runtime/native-knowledge/README.md)已给出原Compose备份、本机scp、230构建/启动/无敏感输出核查及回退命令。旧student-runtime根目录的自定义组件Dockerfile和Compose保留为历史参考，勿用错目录。

验证：本地PyYAML解析通过，学生连接映射、外部卷与无业务COPY静态检查通过，git diff --check通过。本机Docker的WSL集成不可用，未执行docker compose config或实际构建；用户需在230按README运行config --quiet再构建。启动和576705cc业务迁移仍待用户运行结果及后续实施，不记录为已经完成。
