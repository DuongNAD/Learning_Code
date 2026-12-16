"""Test cho task_server.py. Chạy (đứng trong thư mục này): python -m pytest test_task_server.py

Client nối thẳng vào đối tượng server trong cùng tiến trình, không cần stdio.
"""

import asyncio

from mcp import Client

import task_server


async def _liet_ke():
    async with Client(task_server.server) as client:
        return {t.name: t for t in (await client.list_tools()).tools}


async def _goi(project):
    async with Client(task_server.server) as client:
        return await client.call_tool("count_open_tasks", {"project": project})


def test_tool_co_trong_tools_list():
    tools = asyncio.run(_liet_ke())
    assert "count_open_tasks" in tools, "Chưa đăng ký tool (thiếu decorator?)"
    tool = tools["count_open_tasks"]
    assert tool.description and "TODO" not in tool.description, "Cần mô tả tool"
    assert tool.input_schema["required"] == ["project"]
    assert tool.input_schema["properties"]["project"]["type"] == "string"


def test_dem_gci_ra_3():
    kq = asyncio.run(_goi("GCI"))
    assert not kq.is_error, kq.content[0].text
    assert kq.content[0].text == "3"


def test_ml_khong_con_task_mo():
    kq = asyncio.run(_goi("ML"))
    assert not kq.is_error, kq.content[0].text
    assert kq.content[0].text == "0"


def test_project_sai_bao_loi_ro_rang():
    kq = asyncio.run(_goi("XYZ"))
    assert kq.is_error
    loi = kq.content[0].text
    assert "GCI" in loi and "ML" in loi, f"Lỗi nên liệt kê project hợp lệ, nhận: {loi!r}"


def test_khong_doc_ngoai_sandbox():
    kq = asyncio.run(_goi("../../.."))  # thư mục này có TASKS.md thật của khóa AMD
    assert kq.is_error, "Server vừa đọc file ngoài sandbox/"
    assert "GCI" in kq.content[0].text, "Nên từ chối bằng ToolError liệt kê project hợp lệ"
