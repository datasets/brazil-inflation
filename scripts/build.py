"""Build data/*.csv from archive/sgs-*.json (Banco Central do Brasil, SGS series 433 and 13522).
    python3 scripts/build.py        (standard library only)

monthly.csv: monthly and 12-month change, the index chained from the monthly changes, and the currency.
annual.csv: one row per complete year (December on December). currencies.csv: the currencies since 1980.
Stops if the fields change, a month is missing or repeated, or the 12-month change published by the
central bank disagrees with the one computed from the chained index.
"""
import csv, json, pathlib
from decimal import Decimal, getcontext

getcontext().prec = 40
ROOT = pathlib.Path(__file__).resolve().parent.parent

# https://www.bcb.gov.br/ingles/museu-espacos/refmone-i.asp?frame=1
# currency, ISO 4217 code, first day, last day, units of the previous currency exchanged for one unit,
# first month in which it was in use for more than half the month
CURRENCIES = [
    ("Cruzeiro", "BRB", "1970-05-15", "1986-02-27", "1", "1970-05"),
    ("Cruzado", "BRC", "1986-02-28", "1989-01-15", "1000", "1986-03"),
    ("Cruzado novo", "BRN", "1989-01-16", "1990-03-15", "1000", "1989-01"),
    ("Cruzeiro", "BRE", "1990-03-16", "1993-07-31", "1", "1990-03"),
    ("Cruzeiro real", "BRR", "1993-08-01", "1994-06-30", "1000", "1993-08"),
    ("Real", "BRL", "1994-07-01", "", "2750", "1994-07"),
]


def stop(msg):
    raise SystemExit(f"build: {msg}")


def load(series, first):
    out = {}
    for path in sorted((ROOT / "archive").glob(f"sgs-{series}-*.json")):
        for r in json.loads(path.read_text(encoding="utf-8")):
            if set(r) != {"data", "valor"}:
                stop(f"{path.name}: fields changed: {r}")
            d, m, y = r["data"].split("/")
            month = f"{y}-{m}"
            if d != "01" or month in out:
                stop(f"{path.name}: repeated or odd date {r['data']}")
            out[month] = Decimal(r["valor"])
    months = sorted(out)
    y, m = map(int, first.split("-"))
    for month in months:
        if month != f"{y}-{m:02d}":
            stop(f"series {series}: expected {y}-{m:02d}, found {month}")
        y, m = (y, m + 1) if m < 12 else (y + 1, 1)
    return out


def currency(month):
    return [c for c in CURRENCIES if c[5] <= month][-1]


def plain(x):
    """Eight significant figures, never in exponent form."""
    return format(+x.quantize(Decimal(1).scaleb(x.adjusted() - 7)), "f")


monthly, annual = load(433, "1980-01"), load(13522, "1980-12")
if not monthly or max(monthly) != max(annual):
    stop(f"the two series end in different months: {max(monthly)}, {max(annual)}")

months = sorted(monthly)
index, level = {}, Decimal(1)
for m in months:
    level *= 1 + monthly[m] / 100
    index[m] = level
base = index["1993-12"]
index = {m: v / base * 100 for m, v in index.items()}
for m in months[12:]:
    a = index[m] / index[f"{int(m[:4]) - 1}{m[4:]}"] * 100 - 100
    if abs(a - annual[m]) > max(Decimal("0.02"), annual[m] / 1000):
        stop(f"{m}: 12-month change {annual[m]} published, {a:.3f} from the index")

(ROOT / "data").mkdir(exist_ok=True)


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


write("monthly.csv", ["date", "monthly_change", "annual_change", "index", "currency", "currency_code"],
      [[m, monthly[m], annual.get(m, ""), plain(index[m]), *currency(m)[:2]] for m in months])

rows = []
for y in sorted({m[:4] for m in months}):
    ms = [m for m in months if m[:4] == y]
    if len(ms) < 12:
        continue
    hi = max(ms, key=monthly.get)
    rows.append([y, annual[f"{y}-12"], monthly[hi], hi, plain(index[f"{y}-12"]), currency(f"{y}-12")[0]])
write("annual.csv", ["year", "annual_change", "highest_monthly_change", "highest_month", "december_index",
                     "december_currency"], rows)

total, rows = Decimal(1), []
for i, (name, code, start, end, rate, _) in enumerate(CURRENCIES):
    total *= Decimal(rate)
    rows.append([code, name, start, end, rate if i else "", format(total, "f")])
write("currencies.csv", ["currency_code", "currency", "start_date", "end_date", "previous_units_per_unit",
                         "cruzeiros_of_1980_per_unit"], rows)
print(f"latest month {months[-1]}")
