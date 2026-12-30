"""List workflows on 230 using the current Langflow account password."""

import json
import os
from getpass import getpass
from http.client import HTTPConnection
from urllib.parse import urlencode


def main() -> None:
    username = os.getenv("LANGFLOW_USER") or getpass("230 langflow 普通用户名称：")
    password = os.getenv("LANGFLOW_USER_PASSWORD") or getpass("230 langflow 普通用户密码：")
    if not password:
        raise SystemExit("请输入账号密码。")

    connection = HTTPConnection("192.168.100.230", 7860, timeout=15)
    try:
        form = urlencode({"username": username, "password": password})
        connection.request("POST", "/api/v1/login", form, {"Content-Type": "application/x-www-form-urlencoded"})
        response = connection.getresponse()
        if response.status != 200:
            raise SystemExit(f"登录失败，HTTP {response.status}")
        token = json.loads(response.read()).get("access_token")
        if not token:
            raise SystemExit("登录响应缺少 access_token。")

        connection.request("GET", "/api/v1/flows/", headers={"Authorization": f"Bearer {token}"})
        response = connection.getresponse()
        if response.status != 200:
            raise SystemExit(f"读取工作流失败，HTTP {response.status}")
        flows = json.loads(response.read())
        for flow in flows:
            print(flow["id"], flow["name"])
    finally:
        connection.close()


if __name__ == "__main__":
    main()
