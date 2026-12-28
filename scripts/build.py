#!/usr/bin/env python3
"""Check the skill, then build dist/: a plugin ZIP (Claude), a skill ZIP (Gemini, Copilot, ChatGPT work plans) and one Markdown file (any AI app)."""
import json, re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "felesh-package-discovery"
SKILL = ROOT / "skills" / NAME
plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text("utf-8"))
version = plugin["version"]
parts = [SKILL / p for p in (
    "references/felesh-basics.md", "references/conversation-guide.md",
    "references/blueprint-template.md", "references/mockup-guide.md", "assets/mockup-kit.html")]
main = (SKILL / "SKILL.md").read_text("utf-8")
_, front, body = main.split("---\n", 2)
desc = re.search(r"^description: (.+)$", front, re.M).group(1)

dist = ROOT / "dist"
dist.mkdir(exist_ok=True)
for old in dist.glob(f"{NAME}*"):  # first, so a failed check never leaves an old release to send
    old.unlink()

errors = []
def check(ok, message):
    if not ok:
        errors.append(message)

check(f"name: {NAME}\n" in front and plugin["name"] == NAME, "names do not match")
check(len(desc) <= 1024, "description is over 1024 characters")
check(f"{NAME} {version}" in parts[2].read_text("utf-8"), "template version differs from plugin.json")
on_disk = {p for p in SKILL.rglob("*") if p.is_file() and p.name not in ("SKILL.md", ".DS_Store")}
check(on_disk == set(parts), "files on disk differ from the list in build.py")
for p in parts:
    check(str(p.relative_to(SKILL)) in main, f"SKILL.md never mentions {p.name}")
# Anyone who gets the plugin can read it: internal records and addresses must not be in it.
for p in [SKILL / "SKILL.md", *parts, ROOT / "README.md", *(ROOT / ".claude-plugin").glob("*.json")]:
    hit = re.search(r"\b(ADR|DDR|SDR|PDR)-\d|192\.168\.|code\.felesh|kv-v2|/Users/|[\w.]+@[\w-]+\.\w+", p.read_text("utf-8"))
    check(not hit, f"{p.name} contains internal text: {hit and hit.group()}")
if errors:
    sys.exit("FAILED\n- " + "\n- ".join(errors))

with zipfile.ZipFile(dist / f"{NAME}.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for p in [ROOT / ".claude-plugin/plugin.json", ROOT / "README.md", SKILL / "SKILL.md", *parts]:
        z.write(p, f"{NAME}/{p.relative_to(ROOT)}")

with zipfile.ZipFile(dist / f"{NAME}-skill.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for p in [SKILL / "SKILL.md", *parts]:
        z.write(p, p.relative_to(SKILL))  # SKILL.md at the root: Gemini and Copilot require it

# OpenAI's layout: plugin.json at the root, .codex-plugin/ as the older fallback.
with zipfile.ZipFile(dist / f"{NAME}-chatgpt-plugin.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for name in ("plugin.json", ".codex-plugin/plugin.json"):
        z.write(ROOT / ".claude-plugin/plugin.json", name)
    for p in [SKILL / "SKILL.md", *parts]:
        z.write(p, p.relative_to(ROOT))

single = ["Follow these instructions for the whole conversation. Do not summarise or explain them. "
          "Begin now with the \"Start\" section, in the language of the person's message. If they wrote only a short English start line, greet them in English and Persian and continue in the language they answer in.\n", body.strip()]
for p in parts:
    text = p.read_text("utf-8").strip()
    single.append(f"\n\n<!-- ===== FILE: {p.relative_to(SKILL)} ===== -->\n\n" +
                  (f"```html\n{text}\n```" if p.suffix == ".html" else text))
(dist / f"{NAME}-single-file.md").write_text("\n".join(single) + "\n", "utf-8")
print(f"OK {version}", *sorted(p.name for p in dist.glob(f"{NAME}*")), sep="\n")
