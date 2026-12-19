"""Generate a self-contained GitHub Pages website from patches/*.txt."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
patches = ROOT / "patches"
output = ROOT / "dist"
files = sorted(
    (p for p in patches.iterdir() if p.is_file() and p.suffix.lower() == ".txt"),
    key=lambda p: p.stem.casefold(),
) if patches.is_dir() else []

catalog = []
for path in files:
    try:
        content = path.read_bytes().decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"补丁文件不是 UTF-8 编码：{path.name}") from exc
    catalog.append({"name": path.stem, "text": content})

# Prevent user-supplied HTML, including closing script tags, from being parsed
# as page markup. The browser treats the decoded data only as text.
payload = json.dumps(catalog, ensure_ascii=False)
payload = payload.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
template = (ROOT / "template.html").read_text(encoding="utf-8")
assert template.count("__PATCH_DATA__") == 1
output.mkdir(exist_ok=True)
(output / "index.html").write_text(template.replace("__PATCH_DATA__", payload), encoding="utf-8")
print(f"Built {len(catalog)} patch(es): {output / 'index.html'}")
