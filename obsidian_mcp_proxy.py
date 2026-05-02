#!/usr/bin/env python3
import base64
import json
import os
import subprocess
import sys
from urllib.parse import quote


API_KEY = os.environ.get("OBSIDIAN_API_KEY", "")
HTTP_PORT = os.environ.get("OBSIDIAN_HTTP_PORT", "27123")


def ps_rest(method, path, body=None):
    if not API_KEY:
        raise RuntimeError("OBSIDIAN_API_KEY is required")

    uri = f"http://127.0.0.1:{HTTP_PORT}{path}"
    body_script = ""
    if body is not None:
        encoded = base64.b64encode(body.encode("utf-8")).decode("ascii")
        body_script = (
            f"$body=[Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('{encoded}'));"
        )

    script = (
        "[Console]::OutputEncoding=[Text.UTF8Encoding]::new();"
        f"$h=@{{Authorization='Bearer {API_KEY}'}};"
        f"{body_script}"
        "try {"
        f"$r=Invoke-WebRequest -UseBasicParsing -Method {method} -Headers $h "
        f"-Uri '{uri}'"
        + (" -Body $body -ContentType 'text/markdown; charset=utf-8'" if body is not None else "")
        + ";"
        "$c=[string]$r.Content;"
        "[Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($c))"
        "} catch {"
        "Write-Error $_.Exception.Message; exit 1"
        "}"
    )
    proc = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", script],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode:
        raise RuntimeError(proc.stderr.strip() or proc.stdout.strip())
    out = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else ""
    return base64.b64decode(out).decode("utf-8") if out else ""


def read_message():
    headers = {}
    while True:
        line = sys.stdin.buffer.readline()
        if not line:
            return None
        line = line.strip()
        if not line:
            break
        key, value = line.decode("ascii").split(":", 1)
        headers[key.lower()] = value.strip()
    length = int(headers.get("content-length", "0"))
    if length <= 0:
        return None
    return json.loads(sys.stdin.buffer.read(length))


def write_message(payload):
    data = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    sys.stdout.buffer.write(f"Content-Length: {len(data)}\r\n\r\n".encode("ascii") + data)
    sys.stdout.buffer.flush()


TOOLS = [
    {
        "name": "obsidian_list_files_in_vault",
        "description": "Lists files and directories in the Obsidian vault root.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "obsidian_list_files_in_dir",
        "description": "Lists files and directories in an Obsidian vault directory.",
        "inputSchema": {
            "type": "object",
            "properties": {"dirpath": {"type": "string"}},
            "required": ["dirpath"],
            "additionalProperties": False,
        },
    },
    {
        "name": "obsidian_get_file_contents",
        "description": "Gets the markdown contents of a file in the Obsidian vault.",
        "inputSchema": {
            "type": "object",
            "properties": {"filepath": {"type": "string"}},
            "required": ["filepath"],
            "additionalProperties": False,
        },
    },
    {
        "name": "obsidian_append_content",
        "description": "Appends markdown content to a file in the Obsidian vault.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "filepath": {"type": "string"},
                "content": {"type": "string"},
            },
            "required": ["filepath", "content"],
            "additionalProperties": False,
        },
    },
]


def tool_result(text):
    return {"content": [{"type": "text", "text": text}]}


def call_tool(name, args):
    if name == "obsidian_list_files_in_vault":
        return tool_result(ps_rest("GET", "/vault/"))
    if name == "obsidian_list_files_in_dir":
        path = quote(args["dirpath"].strip("/"), safe="/")
        return tool_result(ps_rest("GET", f"/vault/{path}/"))
    if name == "obsidian_get_file_contents":
        path = quote(args["filepath"].strip("/"), safe="/")
        return tool_result(ps_rest("GET", f"/vault/{path}"))
    if name == "obsidian_append_content":
        path = quote(args["filepath"].strip("/"), safe="/")
        current = ""
        try:
            current = ps_rest("GET", f"/vault/{path}")
        except Exception:
            current = ""
        body = current + ("\n" if current and not current.endswith("\n") else "") + args["content"]
        return tool_result(ps_rest("PUT", f"/vault/{path}", body) or "OK")
    raise ValueError(f"Unknown tool: {name}")


def main():
    while True:
        msg = read_message()
        if msg is None:
            break
        if "id" not in msg:
            continue
        try:
            method = msg.get("method")
            if method == "initialize":
                result = {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "obsidian-wsl-proxy", "version": "0.1.0"},
                }
            elif method == "tools/list":
                result = {"tools": TOOLS}
            elif method == "tools/call":
                params = msg.get("params", {})
                result = call_tool(params.get("name"), params.get("arguments") or {})
            else:
                raise ValueError(f"Unsupported method: {method}")
            write_message({"jsonrpc": "2.0", "id": msg["id"], "result": result})
        except Exception as exc:
            write_message(
                {
                    "jsonrpc": "2.0",
                    "id": msg["id"],
                    "error": {"code": -32000, "message": str(exc)},
                }
            )


if __name__ == "__main__":
    main()
