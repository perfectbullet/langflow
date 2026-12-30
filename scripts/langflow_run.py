"""Run a 230 training flow with uv run --no-sync --env-file .env-zj python scripts/langflow_run.py."""

import argparse
import json
import mimetypes
import os
import sys
from contextlib import closing
from http.client import HTTPConnection, HTTPException
from pathlib import Path
from time import monotonic
from urllib.parse import urlencode
from uuid import uuid4

FLOWS = {
    "idea": ("51b5b520-d6e6-4723-b8c7-2972da03843f", "请给出三个银质月亮吊坠的设计方向，简述造型和工艺。"),
    "2d": ("f22218a8-2de3-42c0-884b-1af6c06435d4", "请评审附件中的首饰设计，分别给出美学和可建模性建议。"),
    "3d": ("7f9f2b3e-ad4c-409f-bc42-57ec3a3e1361", "请评审附件中的首饰工艺和可打印性，指出需要 CAD 核验的项目。"),
    "prompt": ("d00bc93e-4c1a-4098-a02f-3185b3941e1b", "请指导我写一个银质月亮吊坠的文生图提示词，背景为白色。"),
}


def request(conn, method, path, headers, body=None):
    conn.request(method, "/api/v1/" + path, body, headers)
    response = conn.getresponse()
    if response.status not in (200, 201):
        # Do not print an entire error response, which may include component inputs.
        error = response.read()
        reason = "custom components are not allowed" if b"custom components are not allowed" in error else response.reason
        raise SystemExit(f"{path} HTTP {response.status}: {reason}")
    return response


def attach(conn, headers, flow_id, image):
    flow = json.load(request(conn, "GET", f"flows/{flow_id}", headers))
    inputs = [node["id"] for node in flow["data"]["nodes"] if node["data"]["type"] == "ChatInput"]
    if len(inputs) != 1:
        raise SystemExit("需要唯一的 ChatInput 节点")
    boundary = uuid4().hex
    mime = mimetypes.guess_type(image.name)[0]
    if mime not in {"image/jpeg", "image/png", "image/webp"}:
        raise SystemExit("请选择 JPEG、PNG 或 WebP 图片")
    prefix = (
        f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="test{image.suffix}"\r\n'
        f"Content-Type: {mime}\r\n\r\n"
    )
    body = prefix.encode() + image.read_bytes() + f"\r\n--{boundary}--\r\n".encode()
    upload_headers = {**headers, "Content-Type": f"multipart/form-data; boundary={boundary}"}
    upload = request(conn, "POST", f"files/upload/{flow_id}", upload_headers, body)
    path = json.load(upload)["file_path"]
    print(f"上传 {image.name} HTTP {upload.status} → {inputs[0]}", file=sys.stderr)
    return {inputs[0]: {"files": [path]}}


def output_text(result):
    for group in result.get("outputs", []):
        for output in group.get("outputs", []):
            message = output.get("results", {}).get("message", {})
            if message.get("text"):
                return message["text"]
    return ""


def consume(response, start):
    count = 0
    final = ""
    for line in response:
        line = line.strip()
        if not line or line.startswith((b":", b"event:", b"id:")):
            continue
        event = json.loads(line.removeprefix(b"data:").strip())
        kind, data = event["event"], event.get("data") or {}
        if kind == "error":
            raise SystemExit(f"流内错误: {str(data.get('error', '未知错误'))[:240]}")
        if kind == "token" and data.get("chunk"):
            if not count:
                print(f"首段 {monotonic() - start:.2f}s", file=sys.stderr)
            count += 1
            print(data["chunk"], end="", flush=True)
        if kind == "end":
            final = output_text(data.get("result") or data)
            break
    else:
        raise SystemExit("连接结束，未收到 end 事件")
    print(f"正文 token 事件 {count} 次", file=sys.stderr)
    if count:
        print()
    elif final:
        print(final)
    else:
        raise SystemExit("未收到正文")


def main():
    parser = argparse.ArgumentParser(description="230 实训工作流，默认流式调用，未指定会话时新建")
    parser.add_argument("--session-id", help="复用同一账号和工作流之前输出的 session_id")
    parser.add_argument("flow", choices=FLOWS)
    parser.add_argument("--text", help="自定义问题")
    parser.add_argument("--image", type=Path, help="上传到该 Flow 的测试图片")
    parser.add_argument("--no-stream", action="store_true", help="一次性返回结果")
    args = parser.parse_args()
    flow_id, question = FLOWS[args.flow]
    username = os.getenv("LANGFLOW_USER")
    password = os.getenv("LANGFLOW_USER_PASSWORD")
    if not username or not password:
        parser.error("请用 --env-file ./.env-zj 加载 LANGFLOW_USER 和 LANGFLOW_USER_PASSWORD")
    with closing(HTTPConnection("192.168.100.230", 7860, timeout=180)) as conn:
        form = urlencode({"username": username, "password": password})
        login = request(conn, "POST", "login", {"Content-Type": "application/x-www-form-urlencoded"}, form)
        headers = {"Authorization": "Bearer " + json.load(login)["access_token"], "Content-Type": "application/json"}
        session = args.session_id or str(uuid4())
        payload = {
            "input_value": args.text or question,
            "session_id": session,
            "input_type": "chat",
            "output_type": "chat",
        }
        if args.image:
            payload["tweaks"] = attach(conn, headers, flow_id, args.image)
        path = f"run/session/{flow_id}?stream={str(not args.no_stream).lower()}"
        print(f"user={username} flow={args.flow} flow_id={flow_id} session_id={session}", file=sys.stderr)
        start = monotonic()
        response = request(conn, "POST", path, headers, json.dumps(payload))
        print(response.status, response.getheader("Content-Type"), file=sys.stderr)
        if args.no_stream:
            text = output_text(json.load(response))
            if not text:
                raise SystemExit("未收到正文")
            print(text)
        else:
            consume(response, start)
        print(f"用时 {monotonic() - start:.2f}s", file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except (OSError, HTTPException, ValueError, KeyError) as exc:
        sys.exit(f"请求或响应解析失败: {exc}")
