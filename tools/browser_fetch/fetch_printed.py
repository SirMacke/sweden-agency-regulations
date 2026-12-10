"""Fetch browser-discovered printed PDF URLs, only where robots permits direct access.

Usage: python tools/browser_fetch/fetch_printed.py manifest.json --pdftotext PATH
A manifest specifies collection, listing, basis, and documents; each document
contains reg, title, url, and optionally amendments (reg, url). A document
can set text_kind to consolidated when printed originals are unavailable;
its amendments are then stored separately as supporting text, not appended.
A part can
have local (a path to its PDF downloaded through Chrome); --local-only prevents
direct requests. The register
itself is not a document. No PDFs are retained in the repository.
"""
import argparse
import csv
import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time
from urllib.parse import urlsplit
from urllib.error import HTTPError
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.robotparser import RobotFileParser


UA = "Mozilla/5.0 (compatible; research-crawler/0.1)"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Fetcher:
    def __init__(self):
        self.last = {}
        self.robots = {}
        self.blocked = set()
        self.opener = build_opener(NoRedirect())

    def request(self, url):
        host = urlsplit(url).netloc
        time.sleep(max(0, 1.5 - (time.monotonic() - self.last.get(host, 0))))
        self.last[host] = time.monotonic()
        with self.opener.open(Request(url, headers={"User-Agent": UA}), timeout=30) as response:
            return response.read()

    def pdf(self, url):
        parsed = urlsplit(url)
        origin = f"{parsed.scheme}://{parsed.netloc}"
        if origin in self.blocked:
            raise ValueError("origin blocked on a previous request")
        if origin not in self.robots:
            try:
                content = self.request(origin + "/robots.txt").decode("utf-8-sig")
                if "<html" in content.lower() or not re.search(r"(?im)^\s*user-agent\s*:", content):
                    raise ValueError("robots.txt not a readable robots policy")
                robot = RobotFileParser()
                robot.parse(content.splitlines())
                self.robots[origin] = robot
            except Exception:
                self.blocked.add(origin)
                raise
        if not self.robots[origin].can_fetch(UA, url):
            raise ValueError("robots.txt disallows URL")
        try:
            data = self.request(url)
        except HTTPError as error:
            # Individual archive files can have stale links. Do not confuse
            # an ordinary missing document with an origin-wide denial.
            if error.code not in (404, 410):
                self.blocked.add(origin)
            raise
        except Exception:
            self.blocked.add(origin)
            raise
        if not data.startswith(b"%PDF-"):
            self.blocked.add(origin)
            raise ValueError("response is not a PDF; stopped direct requests on this origin")
        return data


def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--pdftotext", default="pdftotext")
    parser.add_argument("--local-only", action="store_true")
    parser.add_argument("--save-incomplete-parts", action="store_true",
                        help="Retain readable parts separately when the full base/amendments set is incomplete")
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8-sig"))
    out = Path(__file__).resolve().parents[2] / "incoming" / manifest["collection"]
    (out / "txt").mkdir(parents=True, exist_ok=True)
    fetcher = Fetcher()
    docs, pdfs, failures, scans = [], [], [], []
    with tempfile.TemporaryDirectory() as temp:
        pdf, txt = Path(temp) / "printed.pdf", Path(temp) / "printed.txt"
        for doc in manifest["documents"]:
            reg = doc["reg"]
            parts = [("base", doc)] + [(a["reg"], a) for a in doc.get("amendments", [])]
            texts = []
            for role, part in parts:
                try:
                    if part.get("local"):
                        data = Path(part["local"]).read_bytes()
                        if not data.startswith(b"%PDF-"):
                            raise ValueError("local file is not a PDF")
                    elif args.local_only:
                        raise ValueError(f"not downloaded through Chrome: {part['url']}")
                    else:
                        data = fetcher.pdf(part["url"])
                    pdf.write_bytes(data)
                    pdfs.append(dict(reg=reg, file_role=role, source_url=part["url"],
                                     sha256=hashlib.sha256(data).hexdigest(), bytes=len(data)))
                    subprocess.run([args.pdftotext, "-enc", "UTF-8", "-layout", str(pdf), str(txt)], check=True)
                    extracted = txt.read_text(encoding="utf-8")
                    if not extracted.strip():
                        scans.append(part["reg"])
                        continue
                    texts.append((role, extracted))
                except Exception as error:
                    failures.append(f"{part['reg']}: {error}")
            if len(texts) != len(parts):
                if args.save_incomplete_parts and texts:
                    (out / "partial").mkdir(exist_ok=True)
                    for role, extracted in texts:
                        part_reg = reg if role == "base" else role
                        filename = part_reg.replace(" ", "-").replace(":", "-") + ".txt"
                        (out / "partial" / filename).write_text(extracted, encoding="utf-8", newline="\n")
                continue
            filename = "txt/" + reg.replace(" ", "-").replace(":", "-") + ".txt"
            combined = texts[0][1]
            kind = doc.get("text_kind", "base+amendments" if len(parts) > 1 else "base-only")
            for role, extracted in texts[1:]:
                if kind == "consolidated":
                    evidence = "txt/" + role.replace(" ", "-").replace(":", "-") + ".txt"
                    (out / evidence).write_text(extracted, encoding="utf-8", newline="\n")
                else:
                    combined += f"\n=== AMENDMENT {role} ===\n" + extracted
            (out / filename).write_text(combined, encoding="utf-8", newline="\n")
            docs.append(dict(reg=reg, title=doc["title"], text_file=filename,
                             text_kind=kind,
                             version_note=doc.get("version_note", f"last amendment {parts[-1][0]}" if len(parts) > 1 else ""),
                             source_url=doc["url"], retrieved=datetime.date.today().isoformat()))
    write_csv(out / "docs.csv", "reg,title,text_file,text_kind,version_note,source_url,retrieved".split(","), docs)
    write_csv(out / "pdfs.csv", "reg,file_role,source_url,sha256,bytes".split(","), pdfs)
    notes = [f"# {manifest['collection']} browser fetch", "", f"Listing: {manifest['listing']}",
             manifest["basis"], "", f"Base regulations listed: {len(manifest['documents'])}; complete texts: {len(docs)}; PDFs fetched: {len(pdfs)}; image-only: {len(scans)}.",
             "Text extracted with `pdftotext -enc UTF-8 -layout`; no PDFs committed.",
             "Image-only: " + (", ".join(scans) or "none"), "Failures: " + ("; ".join(failures) or "none")]
    if args.save_incomplete_parts:
        notes[-1] = f"Missing/failed parts: {len(failures)} (see printed-status.csv or gap-status.csv where supplied). Incomplete readable parts retained separately in partial/."
    (out / "NOTES.md").write_text("\n".join(notes) + "\n", encoding="utf-8")
    print("\n".join(notes))
    return int(bool(failures or scans))


if __name__ == "__main__":
    raise SystemExit(main())
