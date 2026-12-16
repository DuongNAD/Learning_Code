"""Thử thách Ngày 3: MCP server một tool, chỉ đọc.

Tool count_open_tasks(project) đếm task CHƯA xong trong sandbox/<project>/TASKS.md.
  - Task chưa xong: dòng (bỏ khoảng trắng đầu dòng) bắt đầu bằng "- [ ]".
  - project hợp lệ: tên một thư mục con của sandbox/ (hiện có GCI, ML).
  - project không hợp lệ: raise ToolError, câu báo lỗi liệt kê các project hợp lệ.
  - Không bao giờ đọc file ngoài sandbox/ (thử project="../../..").

Ví dụ:
    count_open_tasks("GCI") -> 3
    count_open_tasks("ML")  -> 0
    count_open_tasks("XYZ") -> lỗi "Không có project 'XYZ'. Project hợp lệ: GCI, ML"

Kiểm tra:        python -m pytest test_task_server.py
Xem bằng client: python xem_server.py task_server.py count_open_tasks project=GCI
"""

from pathlib import Path

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

SANDBOX = Path(__file__).parent / "sandbox"

server = MCPServer("task-server")


# TODO: đăng ký hàm dưới đây thành tool (xem vi_du_server.py)
def count_open_tasks(project: str) -> int:
    """TODO: một câu mô tả tool, viết cho mô hình đọc."""
    raise NotImplementedError


if __name__ == "__main__":
    server.run()
