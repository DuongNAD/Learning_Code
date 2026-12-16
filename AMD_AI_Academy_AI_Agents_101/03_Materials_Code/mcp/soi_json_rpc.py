"""Soi tận dây: gửi JSON-RPC thô tới MCP server qua stdio và in từng tin nhắn.

Không dùng SDK ở phía client, để thấy đúng những gì đi qua stdin/stdout.
Chạy (đứng trong thư mục này): python soi_json_rpc.py
"""

import json
import subprocess
import sys

server = subprocess.Popen(
    [sys.executable, "vi_du_server.py"],
    stdin=subprocess.PIPE, stdout=subprocess.PIPE,
    stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
)


def gui(tin_nhan: dict) -> None:
    """Ghi một dòng JSON vào stdin; có id thì đọc trả lời."""
    dong = json.dumps(tin_nhan)
    print("client ->", dong)
    server.stdin.write(dong + "\n")  # mỗi tin nhắn một dòng
    server.stdin.flush()
    if "id" in tin_nhan:  # notification không có id
        tl = json.loads(server.stdout.readline())  # trả lời
        dep = json.dumps(tl, ensure_ascii=False, indent=2)
        print("server <-", dep, "\n")


# 1. Chào hỏi: thống nhất phiên bản giao thức và khả năng
chao = {"protocolVersion": "2025-06-18", "capabilities": {},
        "clientInfo": {"name": "soi", "version": "0.1"}}
gui({"jsonrpc": "2.0", "id": 1,
     "method": "initialize", "params": chao})
gui({"jsonrpc": "2.0", "method": "notifications/initialized"})

# 2. Hỏi server có những tool nào
gui({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})

# 3. Gọi tool: một lần mã đúng, một lần mã sai
dung = {"name": "tra_diem", "arguments": {"ma_sv": "SV01"}}
sai = {"name": "tra_diem", "arguments": {"ma_sv": "SV09"}}
gui({"jsonrpc": "2.0", "id": 3,
     "method": "tools/call", "params": dung})
gui({"jsonrpc": "2.0", "id": 4,
     "method": "tools/call", "params": sai})

server.stdin.close()
server.wait(timeout=5)
