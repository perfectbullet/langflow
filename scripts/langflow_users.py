"""Create, enable or promote a user on the 230 Langflow instance."""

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
    parser.add_argument("action", choices=["list", "create", "enable", "promote"])
    parser.add_argument("username", nargs="?")
    parser.add_argument("--enable", action="store_true", help="创建后启用")
    parser.add_argument("--expected-id", help="启用前核对已有账号 ID")
    args = parser.parse_args()
    if args.action == "list":
        if args.username or args.enable or args.expected_id:
            parser.error("list 不需要其他参数")
    elif not args.username:
        parser.error("请指定用户名")
    promote = args.action == "promote"
    if promote and (not args.expected_id or args.enable):
        parser.error("promote 必须指定 --expected-id，且只适用于已启用的账号")
    if args.expected_id and args.action == "create":
        parser.error("--expected-id 仅用于启用已有账号")
    password = os.getenv("LANGFLOW_SUPERUSER_PASSWORD") or getpass("230 langflow 管理员密码：")
    with closing(HTTPConnection("192.168.100.230", 7860, timeout=15)) as conn:
        session = request(conn, "POST", "login", fields={"username": "langflow", "password": password})
        token = session.get("access_token")
        if not token:
            raise SystemExit("登录响应缺少 access_token")
        if args.action == "list":
            print("用户名\t用户 ID\t已启用\t超级用户")
            skip = 0
            while True:
                page = request(conn, "GET", f"users/?skip={skip}&limit=100", token)
                for entry in page["users"]:
                    print(entry["username"], entry["id"], entry["is_active"], entry["is_superuser"], sep="\t")
                skip += len(page["users"])
                if skip >= page["total_count"]:
                    return
                if not page["users"]:
                    raise SystemExit("用户列表分页未完成")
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
        if user["username"] != args.username or (user["is_superuser"] and not promote):
            raise SystemExit("账号名称不匹配或属于管理员")
        if args.expected_id and user["id"] != args.expected_id:
            raise SystemExit("账号 ID 不匹配")

        path = f"users/{user['id']}"
        if promote:
            if not user["is_active"]:
                raise SystemExit("请先启用账号")
            if not user["is_superuser"]:
                request(conn, "PATCH", path, token, {"is_superuser": True})
            result = request(conn, "GET", path, token)
            if result["id"] != user["id"] or result["username"] != args.username or not result["is_superuser"]:
                raise SystemExit("超级用户权限回读核对失败")
            print(result["username"], result["id"], "超级用户")
            return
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
