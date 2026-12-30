平台登录地址：http://192.168.9.39/login/learning-space

学生1 的账号/密码：<学生账号> <学生密码>    authtoken：<平台登录 Token>

学生2 的账号/密码：<学生账号> <学生密码>    authtoken：<平台登录 Token>


1. 使用下面命令换取langflow-gateway 服务的access_token：

curl -i -c /tmp/teacher.cookies   -X POST http://192.168.9.185:30034/auth/token   -H "Cookie: authtoken=<对应上面的authtoken，如果authtoken已过期使用账号登录然后从cookie中复制出来>"

2. 拿到access_token 打开 http://192.168.9.185:30034/lf/  在该站点下设置cookie： langflow_token = <access_token> 即可
