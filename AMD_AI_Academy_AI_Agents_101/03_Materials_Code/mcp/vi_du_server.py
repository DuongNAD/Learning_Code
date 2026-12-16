"""MCP server mẫu: sổ điểm, chỉ đọc (SDK Python chính thức, mcp 2.x).

Cùng khuôn với bài thử thách Ngày 3 nhưng khác nội dung, nên không phải lời giải.
Xem server này có gì: python xem_server.py vi_du_server.py
Gọi thử một tool:     python xem_server.py vi_du_server.py tra_diem ma_sv=SV01
"""

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

server = MCPServer("so-diem")

DIEM = {
    "SV01": {"ten": "An", "diem": [7.5, 9.0, 4.0]},
    "SV02": {"ten": "Bình", "diem": [6.5, 8.0]},
}


@server.tool()
def danh_sach_ma() -> list[str]:
    """Liệt kê mọi mã sinh viên có trong sổ."""
    return list(DIEM)


@server.tool()
def tra_diem(ma_sv: str) -> dict:
    """Tên và điểm trung bình của sinh viên theo mã, vd SV01."""
    ma = ma_sv.strip().upper()
    if ma not in DIEM:
        hop_le = ", ".join(DIEM)
        loi = f"Không có mã {ma_sv!r}. Mã hợp lệ: {hop_le}"
        raise ToolError(loi)  # mô hình đọc được câu này
    sv = DIEM[ma]
    tb = round(sum(sv["diem"]) / len(sv["diem"]), 2)
    return {"ma_sv": ma, "ten": sv["ten"], "trung_binh": tb}


if __name__ == "__main__":
    server.run()  # mặc định: transport stdio
