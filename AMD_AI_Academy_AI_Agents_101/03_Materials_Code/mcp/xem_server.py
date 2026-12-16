"""Client MCP tối giản: mở một server qua stdio, in tools/list, gọi thử một tool.

Cách dùng (PowerShell, đứng trong thư mục này):
    python xem_server.py vi_du_server.py
    python xem_server.py vi_du_server.py tra_diem ma_sv=SV01
    python xem_server.py -m mcp_server_time get_current_time timezone=Asia/Ho_Chi_Minh
Tham số viết dạng ten=gia_tri (tránh JSON trên dòng lệnh, PowerShell 5.1 hay nuốt dấu ").
"""

import asyncio
import json
import sys

from mcp import Client, StdioServerParameters


def doc_tham_so(cap: list[str]) -> dict:
    """Biến ["a=1", "b=xin chào"] thành {"a": 1, "b": "xin chào"}."""
    ket_qua = {}
    for muc in cap:
        ten, _, gia_tri = muc.partition("=")
        try:
            ket_qua[ten] = json.loads(gia_tri)  # số, true, list
        except json.JSONDecodeError:
            ket_qua[ten] = gia_tri  # còn lại: giữ là chuỗi
    return ket_qua


async def main(argv: list[str]) -> None:
    if argv[0] == "-m":  # server là module: python -m <ten>
        args, con_lai = ["-m", argv[1]], argv[2:]
    else:  # server là một file .py
        args, con_lai = [argv[0]], argv[1:]
    python = sys.executable  # chính trình Python đang chạy
    server = StdioServerParameters(command=python, args=args)

    async with Client(server) as client:  # mở tiến trình con
        print("== tools/list ==")
        ket_qua = await client.list_tools()
        for tool in ket_qua.tools:
            s = json.dumps(tool.input_schema, ensure_ascii=False)
            print(f"- {tool.name}: {tool.description}")
            print("  inputSchema:", s)

        if con_lai:
            ten_tool = con_lai[0]
            tham_so = doc_tham_so(con_lai[1:])
            print(f"\n== tools/call {ten_tool} {tham_so} ==")
            kq = await client.call_tool(ten_tool, tham_so)
            print("isError:", kq.is_error)
            for khoi in kq.content:
                print(khoi.text)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    asyncio.run(main(sys.argv[1:]))
