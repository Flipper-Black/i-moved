"""Check every recipe. Run: python3 check.py"""
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).parent
FIELDS = ["name", "country", "domains", "start_url", "source_url", "evidence", "source_checked", "last_tested"]
SECTIONS = ["Before you start", "Steps", "Check it worked", "Watch out"]


def past_date(text):
    try:
        return date.fromisoformat(text) <= date.today()
    except ValueError:
        return False


def problems(text):
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        return ["no frontmatter"]
    meta = dict(line.partition(": ")[::2] for line in match[1].splitlines())
    missing = [field for field in FIELDS if not meta.get(field, "").strip()]
    if missing:
        return [f"missing {field}" for field in missing]

    found = []
    if re.findall(r"^## (.+)$", match[2], re.M) != SECTIONS:
        found.append(f"sections must be: {', '.join(SECTIONS)}")
    start = urlsplit(meta["start_url"])
    host = start.hostname or ""
    # A wrong host here would send people to log in on somebody else's site.
    if not any(host == d or host.endswith("." + d) for d in meta["domains"].split()):
        found.append(f"start_url host {host!r} is not in domains")
    if start.scheme != "https" or urlsplit(meta["source_url"]).scheme != "https":
        found.append("links must use https")
    if meta["evidence"] not in ("read", "summary"):
        found.append("evidence must be read or summary")
    if not past_date(meta["source_checked"]):
        found.append("source_checked must be a date that is not in the future")
    if meta["last_tested"] != "never" and not past_date(meta["last_tested"]):
        found.append("last_tested must be never or a date that is not in the future")
    return found


def main():
    recipes = sorted((ROOT / "skills/i-moved/recipes").glob("*.md"))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    failed = not recipes
    for path in recipes:
        found = problems(path.read_text(encoding="utf-8"))
        if f"recipes/{path.name})" not in readme:
            found.append("not listed in README.md")
        for problem in found:
            print(f"{path.name}: {problem}")
        failed = failed or bool(found)
    print(f"{len(recipes)} recipes checked, {'problems found' if failed else 'all fine'}")
    return failed


if __name__ == "__main__":
    sys.exit(main())
