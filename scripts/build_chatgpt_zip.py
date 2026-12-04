"""Build the ChatGPT plugin ZIP: chatgpt/palmate plus the skill shared with the Claude plugin.

Usage: python3 scripts/build_chatgpt_zip.py [output.zip]   (default: palmate-chatgpt-<version>.zip)
"""
import json
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHATGPT = ROOT / "chatgpt" / "palmate"
SKILLS = ROOT / "plugins" / "palmate" / "skills"

version = json.loads((CHATGPT / "plugin.json").read_text())["version"]
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else f"palmate-chatgpt-{version}.zip")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
    for base, prefix in ((CHATGPT, ""), (SKILLS, "skills/")):
        for path in sorted(p for p in base.rglob("*") if p.is_file()):
            archive.write(path, prefix + path.relative_to(base).as_posix())
print(out)
