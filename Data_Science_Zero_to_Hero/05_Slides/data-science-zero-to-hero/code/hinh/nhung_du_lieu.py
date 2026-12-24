"""Nhúng file dữ liệu vào notebook để người học không phải tải CSV lên Colab.

Chạy: python nhung_du_lieu.py bai-3-1 don_hang.csv
Chạy lại thì thay ô chuẩn bị cũ. Dùng khi file trong code/data thay đổi.
"""
import base64
import json
import sys
import textwrap
import zlib
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
NB = GOC.parent / "notebooks"
LOI = "**Chạy ô ngay dưới đây trước**, mỗi lần bạn mở lại sổ. Ô này tạo sẵn dữ liệu, bạn không cần tải file nào và không cần đọc code bên trong."


def nhung(so, files):
    p = NB / f"{so}.ipynb"
    nb = json.loads(p.read_text(encoding="utf-8"))
    cs = [c for c in nb["cells"] if not c.get("metadata", {}).get("chuan_bi")]
    goi = "".join(f'DU_LIEU["{f}"] = """\n' + textwrap.fill(base64.b64encode(zlib.compress((GOC / "data" / f).read_bytes(), 9)).decode(), 110) + '\n"""\n' for f in files)
    code = ('#@title Ô chuẩn bị dữ liệu: chỉ cần chạy { display-mode: "form" }\n'
            "import base64\nimport zlib\nfrom pathlib import Path\n\nDU_LIEU = {}\n" + goi +
            "for ten, noi_dung in DU_LIEU.items():\n"
            '    if not any((Path(thu_muc) / ten).exists() for thu_muc in ["../code/data", "data", "."]):\n'
            "        Path(ten).write_bytes(zlib.decompress(base64.b64decode(noi_dung)))\n"
            'print("Dữ liệu đã sẵn sàng:", ", ".join(DU_LIEU))')
    them = [{"cell_type": "markdown", "metadata": {"chuan_bi": True}, "source": [LOI]},
            {"cell_type": "code", "execution_count": None, "metadata": {"chuan_bi": True, "cellView": "form", "jupyter": {"source_hidden": True}},
             "outputs": [], "source": code.splitlines(keepends=True)}]
    if any("id" in c for c in cs):
        for i, c in enumerate(them):
            c["id"] = f"chuan-bi-{i}"
    nb["cells"] = cs[:1] + them + cs[1:]
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(so, files, "ok")


if __name__ == "__main__":
    nhung(sys.argv[1], sys.argv[2:])
