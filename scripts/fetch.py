"""Download Brazil's IPCA inflation series from the Banco Central do Brasil (SGS API) into archive/.
    python3 scripts/fetch.py        (standard library only)

Series 433 is the monthly change in the IPCA, 13522 the change over 12 months. The API wants a start and
end date and at most ten years a request, so each series arrives as one JSON file per decade.
Writes archive/sgs-<series>-<decade>.json as downloaded and archive/sources.json (URL, bytes, sha256, date).
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{}/dados?formato=json&dataInicial=01/01/{}&dataFinal=31/12/{}"


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                body = r.read()
            rows = json.loads(body)  # the API sometimes answers with an HTML error page
            if not isinstance(rows, list) or not rows:
                raise ValueError(f"no rows: {body[:200]!r}")
            return body
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(5 * attempt)


files = []
today = datetime.date.today()
for series in (433, 13522):
    for start in range(1980, today.year + 1, 10):
        if start == today.year and today.month < 3:
            continue  # a new decade has no figures until its January is published in February
        url = URL.format(series, start, start + 9)
        body = get(url)
        name = f"sgs-{series}-{start}s.json"
        (ARCHIVE / name).write_bytes(body)
        files.append({"name": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
        print(f"{name}: {len(body)} bytes")
        time.sleep(1)
meta = {"retrieved": today.isoformat(), "userAgent": UA, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
