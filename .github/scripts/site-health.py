from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
PAGES = [
    "index.html", "help.html", "my-journey.html", "my-stats.html",
    "journey-snapshot.html", "travel-maps.html", "my-plans.html", "my-flights.html",
    "my-drives.html",
]

class PageAudit(HTMLParser):
    def __init__(self, page):
        super().__init__(convert_charrefs=True)
        self.page = page
        self.ids = set()
        self.errors = []
        self.inline_scripts = []
        self.current_script = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        element_id = attrs.get("id")
        if element_id:
            if element_id in self.ids:
                self.errors.append(f"duplicate id #{element_id}")
            self.ids.add(element_id)

        for attr in ("src", "href", "poster"):
            value = attrs.get(attr)
            if not value:
                continue
            parsed = urlsplit(value)
            if parsed.scheme or parsed.netloc or value.startswith("#") or not parsed.path:
                continue
            target = (ROOT / self.page.parent / unquote(parsed.path)).resolve()
            if not target.exists():
                self.errors.append(f"missing local {attr}: {value}")

        if tag.lower() == "script":
            script_type = (attrs.get("type") or "").lower()
            if "src" not in attrs and script_type not in ("application/json", "application/ld+json"):
                self.current_script = []

    def handle_data(self, data):
        if self.current_script is not None:
            self.current_script.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "script" and self.current_script is not None:
            self.inline_scripts.append("".join(self.current_script))
            self.current_script = None

def main():
    total_scripts = 0
    failures = []
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_dir = Path(temp_dir)
        for relative in PAGES:
            page = ROOT / relative
            if not page.is_file():
                failures.append(f"{relative}: required production page is missing")
                continue
            audit = PageAudit(Path(relative))
            audit.feed(page.read_text(encoding="utf-8"))
            failures.extend(f"{relative}: {error}" for error in audit.errors)
            for number, source in enumerate(audit.inline_scripts, 1):
                script_file = temp_dir / f"{page.stem}-{number}.js"
                script_file.write_text(source, encoding="utf-8")
                result = subprocess.run(
                    ["node", "--check", str(script_file)],
                    capture_output=True, text=True
                )
                total_scripts += 1
                if result.returncode:
                    failures.append(
                        f"{relative} inline script {number}: "
                        f"{(result.stderr or result.stdout).strip()}"
                    )

    index_source = (ROOT / "index.html").read_text(encoding="utf-8")
    for required in (
        "flightLog", "driveLog", "dashboardSlots", "data.flightLog!==undefined",
        "data.driveLog!==undefined", "data.dashboardSlots!==undefined", "version:3",
    ):
        if required not in index_source:
            failures.append(f"index.html: backup protection is missing {required!r}")

    worker_source = (ROOT / "sw.js").read_text(encoding="utf-8")
    for required in (
        "url.origin!==self.location.origin",
        "key.startsWith(CACHE_PREFIX)",
        "This Full Bucket resource is not available offline.",
    ):
        if required not in worker_source:
            failures.append(f"sw.js: expected offline-safety rule is missing {required!r}")
    if ".catch(()=>caches.match('./index.html'))" in worker_source:
        failures.append("sw.js: old catch-all Home-page fallback is still present")

    for relative in PAGES:
        source = (ROOT / relative).read_text(encoding="utf-8")
        if "eval(" in source or "new Function(" in source:
            failures.append(f"{relative}: dynamic code execution pattern detected")

    if failures:
        print("SITE HEALTH CHECK FAILED")
        for failure in failures:
            print(f" - {failure}")
        raise SystemExit(1)

    print(f"SITE HEALTH CHECK PASSED: {len(PAGES)} production pages, "
          f"{total_scripts} inline JavaScript blocks, no duplicate IDs, "
          "and all local HTML asset references resolve.")

if __name__ == "__main__":
    main()
