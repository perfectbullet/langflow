# SQL数据库组件Credential兼容性调查

用户要求继续核查：已有数据库组件及合法连接，为什么仍不能使用。此次只读源码，并在17863临时Python进程中用虚构DSN做输入验证；未注册/持久化组件、未连接数据库、未修改服务或凭据类型。

## 结论更正

不能泛化为“官方数据库组件不接受数据库凭据”或“必须用Knowledge才能连接”。准确原因是当前SQLComponent.database_url定义为MessageTextInput，而Credential全局变量在运行时包装成SecretStr；通用输入校验拒绝向普通字段注入SecretStr。

这是该组件连接输入类型与统一凭据保护之间的兼容缺口，数据库驱动和用户账号连接本身不因此失效。SQL组件当前接受普通字符串DSN，但不建议把含密码DSN降为Generic或硬编码进Flow作为正式方案。

## 源码证据

- `src/lfx/src/lfx/components/data_source/sql_executor.py`：database_url为MessageTextInput；后续用SQLDatabase.from_uri连接。
- `src/lfx/src/lfx/inputs/inputs.py`：MessageTextInput拒绝Credential产生的SecretStr；SecretStrInput设置password=true，可承接Credential。
- `src/lfx/src/lfx/custom/custom_component/component.py::_wrap_if_secret`：秘密输入在组件执行边界解包为字符串，维持客户端连接参数兼容；秘密输入同时参与脱敏处理。
- `src/bundles/lfx-bundles/src/lfx_bundles/pgvector/pgvector.py`：官方PGVector集成的pg_server_url已经采用SecretStrInput，说明数据库连接本身适合秘密输入；此bundle与当前SQL组件/Knowledge不是同一个组件。

以上路径均位于/home/zj/aigc/langflow。

## 临时对象验证

| 测试 | 结果 |
| --- | --- |
| 原SQLComponent设置虚构普通字符串DSN | 通过输入校验 |
| 原SQLComponent设置同内容SecretStr | 拒绝，ValueError |
| 临时SQL对象仅将database_url输入换为SecretStrInput，再设置SecretStr | 通过，组件执行属性解析为str |

首次尝试stdin内定义临时子类，被Langflow源码自省机制拒绝；后改为临时原SQL对象替换单个_input，仅验证输入层。没有做目标数据库真实查询或脱敏回归，不能记为完整补丁验收通过。

## 可选修复方向

若保留SQL节点，正确工程修复是把该连接字段声明为SecretStrInput，并核查旧Flow元数据兼容、错误/Trace脱敏及目标版本部署。应作为组件小补丁/受控适配处理，而不是关闭Credential保护；仅把画布字段显示成密码不保证后端实际输入类已改变。当前没有发现一个环境变量能让该已定义的普通输入自动变成秘密输入。

若按用户已选官方Knowledge方案，数据库连接留在Postgres后端PGVECTOR_CONNECTION_STRING配置，业务Flow换Knowledge节点，避免这个SQL字段。两者是不同实现选择，后者不是修复数据库连接的唯一途径。官方PGVector秘密连接字段也是可研究路径，但要单独验证bundle依赖、表结构和知识库管理要求，不能直接当作Knowledge等价物。

当前只完成调查，未实施上述补丁或Knowledge迁移。
