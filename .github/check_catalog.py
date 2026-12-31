"""Check repository links and published release assets in the public catalogue."""
import json
import os
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

repo = "LuckDMST/qiyuan-q05-mods"
releases = {}
page = 1
while True:
    url = f"https://api.github.com/repos/{repo}/releases?per_page=100&page={page}"
    headers = {"Accept": "application/vnd.github+json"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        batch = json.load(response)
    for release in batch:
        if not release["draft"]:
            releases[release["tag_name"]] = {a["name"] for a in release["assets"]}
    if len(batch) < 100:
        break
    page += 1

def valid(source, link):
    url = urlsplit(link)
    path = unquote(url.path)
    if url.netloc == "github.com" and path.startswith(f"/{repo}/releases/"):
        kind, _, rest = path[len(f"/{repo}/releases/"):].partition("/")
        if kind == "tag":
            return rest in releases
        if kind == "download":
            tag, _, name = rest.partition("/")
            return name in releases.get(tag, set())
    if url.netloc == "raw.githubusercontent.com" and path.startswith(f"/{repo}/main/"):
        target = Path(path[len(f"/{repo}/main/"):])
    elif url.scheme or url.netloc:
        return True
    else:
        target = source.parent / path if path else source
    if not target.resolve().is_relative_to(Path.cwd()) or not target.exists():
        return False
    if url.fragment and target.suffix == ".md":
        headings = re.findall(r"^#+\s+(.+)$", target.read_text(encoding="utf-8"), re.M)
        return unquote(url.fragment) in {
            re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings
        }
    return True

errors = []
for source in Path(".").rglob("*.md"):
    body = source.read_text(encoding="utf-8")
    for link in re.findall(r"\]\(([^)\s]+)\)", body):
        if not valid(source, link):
            errors.append(f"{source} — {link}")
if errors:
    raise SystemExit("\n".join(errors))
print("Ссылки на файлы, разделы, релизы и вложения в порядке.")
