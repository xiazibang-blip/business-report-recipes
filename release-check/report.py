"""Write a local, self-contained release report from two trusted PNG screenshots."""

import argparse
import base64
import html
import struct
from pathlib import Path

MAX_BYTES = 8 * 1024 * 1024


def panel(path: Path, label: str, note: str) -> tuple[str, int]:
    """Embed an original PNG and escape all user-provided captions."""
    if not path.is_file() or path.stat().st_size > MAX_BYTES:
        raise ValueError("Use a local PNG up to 8 MiB per screenshot.")
    data = path.read_bytes()
    if (len(data) < 45 or not data.startswith(b"\x89PNG\r\n\x1a\n")
            or data[12:16] != b"IHDR" or data[-8:-4] != b"IEND"):
        raise ValueError("Expected a complete PNG file.")
    width, height = struct.unpack(">II", data[16:24])
    if not width or not height or width * height > 32_000_000:
        raise ValueError("Use an image with up to 32 million pixels.")
    image = base64.b64encode(data).decode("ascii")
    block = f"""
    <figure>
      <header><b>{label}</b><span>{width} × {height} px</span></header>
      <div tabindex="0" aria-label="{label} capture, scroll to inspect">
        <img src="data:image/png;base64,{image}" alt="{label} screenshot">
      </div>
      <figcaption>{html.escape(note)}</figcaption>
    </figure>"""
    return block, width


def build(before: Path, after: Path, title: str, old: str, new: str) -> str:
    """Build a two-panel document without external assets or scripts."""
    left, first_width = panel(before, "Before", old)
    right, second_width = panel(after, "After", new)
    if first_width != second_width:
        raise ValueError("Use the same pixel width for both captures.")
    safe_title = html.escape(title)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy"
 content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>{safe_title}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f5f6f3;color:#132e30;
font:16px/1.55 system-ui,sans-serif}}main{{margin:auto;max-width:1340px;padding:4vw}}
small,footer{{color:#496865;font-size:14px}}small{{letter-spacing:.11em;font-weight:700}}
h1{{max-width:30em;font:normal clamp(28px,4vw,50px)/1.15 Georgia,serif;
margin:14px 0 26px;letter-spacing:-.02em;overflow-wrap:anywhere}}
section{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}
figure{{margin:0;min-width:0;background:white;border:1px solid #c8d6d0;border-radius:12px;overflow:hidden}}
header,figcaption{{padding:16px 20px}}header{{display:flex;align-items:center;
justify-content:space-between;gap:8px;background:#f6e9d7;color:#704314}}
figure+figure header{{background:#daefe4;color:#175546}}span{{font-size:13px}}
div{{overflow:auto;max-height:58vh;border-bottom:1px solid #d7e2df}}
div:focus-visible{{outline:3px solid #23715c;outline-offset:-3px}}img{{display:block;width:100%}}
figcaption{{white-space:pre-line;overflow-wrap:anywhere}}footer{{margin-top:20px}}
@media(max-width:740px){{section{{grid-template-columns:1fr}}main{{padding:24px 16px}}}}
@media print{{main{{padding:0}}section{{display:block}}figure{{margin-bottom:24px}}
div{{max-height:none;overflow:visible}}footer{{display:none}}}}
</style></head><body>
<main><small>WEBSITE RELEASE CHECK</small><h1>{safe_title}</h1>
<section>{left}{right}</section>
<footer>Scroll inside either panel to inspect the page. These images document appearance.
Check the live workflow separately.</footer></main></body></html>
"""


def main() -> None:
    """Create a new file, preserving existing reports."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--title", required=True)
    parser.add_argument("--old", required=True, help="What was wrong?")
    parser.add_argument("--new", required=True, help="What changed?")
    parser.add_argument("--output", type=Path, default=Path("release-check.html"))
    args = parser.parse_args()
    try:
        if args.output.suffix.lower() != ".html":
            raise ValueError("Choose an output filename ending in .html.")
        report = build(args.before, args.after, args.title, args.old, args.new)
        with args.output.open("x", encoding="utf-8") as dest:
            dest.write(report)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
