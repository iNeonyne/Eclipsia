#!/usr/bin/env python3
"""Minimal PixelLab MCP client. Token comes from PIXELLAB_TOKEN env only; never printed/stored."""
import json, os, sys, urllib.request, urllib.error

URL = "https://api.pixellab.ai/mcp"
TOKEN = os.environ.get("PIXELLAB_TOKEN", "")
if not TOKEN:
    sys.exit("PIXELLAB_TOKEN env missing")

_session = None
_id = 0

def _post(payload):
    global _session
    headers = {
        "Authorization": "Bearer " + TOKEN,
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    if _session:
        headers["Mcp-Session-Id"] = _session
    req = urllib.request.Request(URL, data=json.dumps(payload).encode(), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            sid = r.headers.get("Mcp-Session-Id") or r.headers.get("mcp-session-id")
            if sid:
                _session = sid
            body = r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        raise SystemExit(f"HTTP {e.code}: {body[:2000]}")
    if not body.strip():
        return None
    # SSE or plain JSON
    if body.lstrip().startswith("{"):
        return json.loads(body)
    result = None
    for line in body.splitlines():
        if line.startswith("data:"):
            data = line[5:].strip()
            if data and data != "[DONE]":
                try:
                    result = json.loads(data)
                except json.JSONDecodeError:
                    pass
    return result

def rpc(method, params=None, notify=False):
    global _id
    _id += 1
    payload = {"jsonrpc": "2.0", "method": method}
    if not notify:
        payload["id"] = _id
    if params is not None:
        payload["params"] = params
    resp = _post(payload)
    if notify:
        return None
    if resp is None:
        raise SystemExit(f"empty response for {method}")
    if "error" in resp:
        raise SystemExit(f"RPC error {method}: {json.dumps(resp['error'])[:2000]}")
    return resp.get("result")

def init():
    rpc("initialize", {
        "protocolVersion": "2025-03-26",
        "capabilities": {},
        "clientInfo": {"name": "eclipsia-agent", "version": "1.0"},
    })
    rpc("notifications/initialized", {}, notify=True)

def call_tool(name, arguments):
    result = rpc("tools/call", {"name": name, "arguments": arguments})
    # strip any embedded images to keep output small; note their presence
    texts = []
    if isinstance(result, dict):
        for item in result.get("content", []) or []:
            if item.get("type") == "text":
                texts.append(item.get("text", ""))
            elif item.get("type") == "image":
                texts.append(f"[image {item.get('mimeType','')} {len(item.get('data',''))} b64 chars]")
        sc = result.get("structuredContent")
        if sc:
            texts.append("STRUCTURED: " + json.dumps(sc)[:4000])
        if result.get("isError"):
            texts.append("[isError]")
    return "\n".join(texts) if texts else json.dumps(result)[:4000]

if __name__ == "__main__":
    init()
    tool = sys.argv[1]
    args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    print(call_tool(tool, args))
