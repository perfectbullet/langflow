"""Create or enable a regular user on the 230 Langflow instance."""

import argparse
import json
import os
from contextlib import closing
from getpass import getpass
from http.client import HTTPConnection
from urllib.parse import urlencode


def request(conn, method, path, token=None, fields=None):
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    body = None
    if fields:
        if path == "login":
            headers["Content-Type"] = "application/x-www-form-urlencoded"
            body = urlencode(fields)
        else:
            headers["Content-Type"] = "application/json"
            body = json.dumps(fields)
    conn.request(method, f"/api/v1/{path}", body, headers)
    response = conn.getresponse()
    data = response.read()
    if response.status not in (200, 201):
        raise SystemExit(f"{method} {path} 失败，HTTP {response.status}")
    return json.loads(data)


def main():
    parser = argparse.ArgumentParser(description="管理 230:7860 的普通用户")
    parser.add_argument("action", choices=["create", "enable"])
    parser.add_argument("username")
    parser.add_argument("--enable", action="store_true", help="创建后启用")
    parser.add_argument("--expected-id", help="启用前核对已有账号 ID")
    args = parser.parse_args()
    if args.expected_id and args.action == "create":
        parser.error("--expected-id 仅用于启用已有账号")
    password = os.getenv("LANGFLOW_SUPERUSER_PASSWORD") or getpass("230 langflow 管理员密码：")
    with closing(HTTPConnection("192.168.100.230", 7860, timeout=15)) as conn:
        session = request(conn, "POST", "login", fields={"username": "langflow", "password": password})
        token = session.get("access_token")
        if not token:
            raise SystemExit("登录响应缺少 access_token")
        query = urlencode({"username": args.username})
        users = request(conn, "GET", f"users/?{query}", token)["users"]
        if args.action == "create":
            if users:
                raise SystemExit("已有同名用户，如需启用请使用 enable")
            new_password = getpass("新用户密码：")
            if not new_password or new_password != getpass("再次输入新用户密码："):
                raise SystemExit("密码为空或两次输入不一致")
            fields = {"username": args.username, "password": new_password}
            user = request(conn, "POST", "users/", token, fields)
        else:
            if len(users) != 1:
                raise SystemExit("未找到唯一匹配账号")
            user = users[0]
        if user["username"] != args.username or user["is_superuser"]:
            raise SystemExit("账号名称不匹配或属于管理员")
        if args.expected_id and user["id"] != args.expected_id:
            raise SystemExit("账号 ID 不匹配")

        path = f"users/{user['id']}"
        enable = args.action == "enable" or args.enable
        if enable and not user["is_active"]:
            request(conn, "PATCH", path, token, {"is_active": True})
        result = request(conn, "GET", path, token)
        if result["id"] != user["id"] or result["username"] != args.username or result["is_superuser"]:
            raise SystemExit("账号回读核对失败")
        print(result["username"], result["id"], "已启用" if result["is_active"] else "待启用")
        if enable and not result["is_active"]:
            raise SystemExit("启用未生效")


if __name__ == "__main__":
    main()
