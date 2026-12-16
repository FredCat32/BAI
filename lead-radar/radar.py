#!/usr/bin/env python3
"""
Berks commercial / restaurant early-lead radar.

Pulls public signals (Ag opening inspections via BerksConnect, coming-soon
trackers, PA DOS filings) and scores how early they are for trades that sell
into kitchens and build-outs (stone, TI, etc.).

Usage:
  python3 radar.py --days 14
  python3 radar.py --days 14 --out report
"""

from __future__ import annotations

import argparse
import json
import re
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from datetime import date, datetime, timedelta
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

USER_AGENT = "BerksLeadRadar/1.0 (+local; research)"
FOOD_WORDS = re.compile(
    r"\b(restaurant|cafe|coffee|bakery|pizza|taco|chicken|bar|grill|"
    r"deli|bistro|brewery|brew|kitchen|food|diner|steak|sushi|"
    r"hibachi|taqueria|pizzeria|sandwich|burger|ice cream|grocery|"
    r"catering|eatery|pub|tavern|hot chicken|ramen)\b",
    re.I,
)
NOISE_WORDS = re.compile(
    r"\b(holding|holdings|investments?|capital|properties|realty|"
    r"bookkeeping|consulting|wellness|learning|guild|painting|"
    r"auto collision|storage|veterinary|school|apartment)\b",
    re.I,
)


@dataclass
class Lead:
    name: str
    address: str
    city: str
    signal_date: str
    signal_type: str
    source: str
    source_url: str
    stage: str
    score: int
    why: str
    notes: str = ""


def fetch(url: str, timeout: int = 45) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript"}:
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript"} and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if self._skip:
            return
        text = data.strip()
        if text:
            self.parts.append(text)

    def text(self) -> str:
        return "\n".join(self.parts)


def html_to_text(html: str) -> str:
    p = TextExtractor()
    p.feed(html)
    return p.text()


def parse_date(token: str) -> date | None:
    token = token.strip().rstrip(".")
    for fmt in ("%b %d, %Y", "%B %d, %Y", "%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(token, fmt).date()
        except ValueError:
            continue
    return None


def in_window(d: date | None, start: date, end: date) -> bool:
    return d is not None and start <= d <= end


def score_signal(signal_type: str, stage: str) -> tuple[int, str, str]:
    """Higher = earlier / more useful for fabricator outreach."""
    key = f"{signal_type}|{stage}".lower()
    if any(
        x in key
        for x in (
            "demolition",
            "renovation begun",
            "renovation underway",
            "fit-out",
            "registered to address",
            "approvals / setup",
            "complete remodel",
        )
    ):
        return 90, "early", "Space chosen / build-out starting; fabricator often not locked"
    if "coming soon update" in key or "renovation /" in key:
        return 85, "early", "Active pre-open update — still time to bid counters"
    if "space turning over" in key or "liquor" in key:
        return 80, "early", "Space about to change hands — early intro window"
    if "projected open this month" in key:
        return 35, "late", "Opening this month — likely too late for counters unless delayed"
    if "coming soon" in key and "open" not in stage.lower():
        return 75, "early-mid", "Public coming-soon; still pre-open, may still need counters"
    if "land development" in key or "preliminary plan" in key or "final plan" in key:
        return 85, "early", "Planning/land-dev signal before or during construction"
    if "opening inspection" in key or "just opened" in key:
        return 25, "late", "Ag opening inspection / just opened — usually too late for counters"
    if "grand opening" in key or "soft opening" in key or "now open" in key:
        return 15, "late", "Already opening or open"
    if "dos filing" in key or "entity filing" in key:
        return 55, "watch", "New entity — noisy; only useful if food/restaurant name + address"
    return 50, "mid", "Signal present; verify build-out status before outreach"


def parse_berksconnect(text: str, start: date, end: date) -> list[Lead]:
    leads: list[Lead] = []
    # Blocks look like: ### Name \n address· Mon DD, YYYY \n description \n ... Source: ...
    blocks = re.split(r"\n(?=### )", text)
    for block in blocks:
        m = re.match(
            r"###\s+(.+?)\n(.+?)·\s*([A-Za-z]+ \d{1,2}, \d{4})\n(.+?)(?:\nView record|\nJust Opened|\nBeing Built|\nSource:|\Z)",
            block,
            re.S,
        )
        if not m:
            continue
        name, addr_line, date_s, desc = (x.strip() for x in m.groups())
        d = parse_date(date_s)
        if not in_window(d, start, end):
            continue
        stage_m = re.search(r"(Just Opened|Being Built|Coming Soon)[^\n]*", block)
        stage = stage_m.group(0) if stage_m else "unknown"
        source_m = re.search(r"Source:\s*([^\n]+)", block)
        source = source_m.group(1).strip() if source_m else "BerksConnect"
        signal_type = "opening inspection" if "inspection" in desc.lower() else "construction/planning"
        if "land development" in desc.lower() or "plan for" in desc.lower():
            signal_type = "land development"
        # Keep food/drink or commercial kitchen-ish; drop pure industrial unless food
        foodish = bool(FOOD_WORDS.search(name + " " + desc)) or "Food & Drink" in block
        if not foodish and "Food" not in stage and "restaurant" not in desc.lower():
            # Still include Being Built commercial small pads? skip industrial noise
            if NOISE_WORDS.search(name + " " + desc) and not foodish:
                continue
            if not foodish:
                continue
        score, stage_label, why = score_signal(signal_type, stage + " " + desc)
        city = ""
        if "," in addr_line:
            city = addr_line.split(",")[-1].strip()
        leads.append(
            Lead(
                name=name,
                address=addr_line,
                city=city,
                signal_date=d.isoformat(),
                signal_type=signal_type,
                source=source,
                source_url="https://berksconnect.com/new-openings",
                stage=stage_label,
                score=score,
                why=why,
                notes=desc[:240],
            )
        )
    return leads


def parse_berkscountyeats_coming_soon(text: str, start: date, end: date) -> list[Lead]:
    """Parse Name / City / Projected Opening / body blocks; keep signals dated in window."""
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    leads: list[Lead] = []
    i = 0
    while i < len(lines) - 2:
        if lines[i + 2].startswith("Projected Opening:"):
            name, city, projected = lines[i], lines[i + 1], lines[i + 2]
            # gather body until next Projected Opening triplet
            j = i + 3
            body_parts: list[str] = []
            while j < len(lines):
                if (
                    j + 2 < len(lines)
                    and lines[j + 2].startswith("Projected Opening:")
                    and not lines[j].startswith("Projected Opening:")
                ):
                    break
                if lines[j].startswith("Broadcast District"):
                    break
                if lines[j].startswith("New Business Registrations"):
                    break
                body_parts.append(lines[j])
                j += 1
            body = " ".join(body_parts)
            i = j

            if name in {"Unknown"} and "liquor" not in body.lower():
                continue

            signal_date = None
            signal_type = "coming soon"

            soft = re.search(r"soft opening on (December \d{1,2})", body, re.I)
            grand = re.search(r"grand opening(?: event)?(?: will be held)? on (December \d{1,2})", body, re.I)
            reg = re.search(r"registered to the address[^.]*?on (December \d{1,2})", body, re.I)
            if not reg:
                reg = re.search(r"was registered[^.\n]{0,60}?on (December \d{1,2})", body, re.I)
            inspect = re.search(r"opening inspection on ((?:November|December) \d{1,2})", body, re.I)
            closing = re.search(r"closing (December \d{1,2})", body, re.I)

            if soft:
                signal_date = parse_date(f"{soft.group(1)}, 2026")
                signal_type = "soft opening announced"
            elif grand:
                signal_date = parse_date(f"{grand.group(1)}, 2026")
                signal_type = "grand opening announced"
            elif reg:
                signal_date = parse_date(f"{reg.group(1)}, 2026")
                signal_type = "entity registered to address"
            elif inspect:
                signal_date = parse_date(f"{inspect.group(1)}, 2026")
                signal_type = "opening inspection"
            elif closing:
                signal_date = parse_date(f"{closing.group(1)}, 2026")
                signal_type = "space turning over (liquor/closing)"
            elif re.search(r"announcement was made in December|announced in December", body, re.I):
                signal_date = date(2026, 12, 10)
                signal_type = "renovation / coming soon update"
            elif re.search(r"mural was completed inside the space in December", body, re.I):
                signal_date = date(2026, 12, 10)
                signal_type = "fit-out in progress"
            elif re.search(r"In a December social media post", body, re.I):
                signal_date = date(2026, 12, 10)
                signal_type = "approvals / setup in progress"
            elif re.search(r"demolition phase|ongoing demolition", body, re.I):
                # undated but active pre-build; attribute to page update if in window
                if in_window(date(2026, 12, 14), start, end):
                    signal_date = date(2026, 12, 14)
                    signal_type = "demolition / pre-build"
            elif re.search(r"complete remodel|currently under renovation|renovations are well underway|work is ongoing", body, re.I):
                if in_window(date(2026, 12, 14), start, end):
                    signal_date = date(2026, 12, 14)
                    signal_type = "renovation underway"
            elif re.search(r"Projected Opening:\s*December", projected, re.I):
                # opening this month — treat as late/mid signal on window end
                if in_window(date(2026, 12, 14), start, end):
                    signal_date = date(2026, 12, 14)
                    signal_type = "projected open this month"

            if not in_window(signal_date, start, end):
                continue

            score, stage_label, why = score_signal(signal_type, signal_type + " " + projected)
            addr_m = re.search(
                r"(\d{1,5}\s+[A-Za-z0-9 .'-]+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Highway|Trail|Trl|Drive|Dr)\.?)",
                body,
            )
            address = addr_m.group(1) if addr_m else city
            leads.append(
                Lead(
                    name=name,
                    address=address,
                    city=city,
                    signal_date=signal_date.isoformat(),
                    signal_type=signal_type,
                    source="Berks County Eats",
                    source_url="https://berkscountyeats.com/news/coming-soon/",
                    stage=stage_label,
                    score=score,
                    why=why,
                    notes=(" ".join(body.split())[:280]),
                )
            )
            continue
        i += 1
    return leads


def parse_berkscountyeats_opened(text: str, start: date, end: date) -> list[Lead]:
    leads: list[Lead] = []
    # December section entries
    for m in re.finditer(
        r"(Crystal Palace[^\n]*|The Social[^\n]*|Pulse Cafe[^\n]*)\n(.+?)(?=\n\n|\n[A-Z]|\Z)",
        text,
        re.S,
    ):
        title = m.group(1).strip()
        body = m.group(2).strip()
        d = None
        if "December 12" in body:
            d = date(2026, 12, 12)
        elif "December 4" in body:
            d = date(2026, 12, 4)
        elif "December" in title or "December" in body:
            dm = re.search(r"December (\d{1,2})", body)
            if dm:
                d = date(2026, 12, int(dm.group(1)))
        if not in_window(d, start, end):
            continue
        name = re.sub(r"\s+(Reading|West Reading|Wyomissing).*$", "", title).strip()
        city_m = re.search(r"(Reading|West Reading|Wyomissing)", title)
        city = city_m.group(1) if city_m else ""
        addr_m = re.search(r"(\d{1,5}\s+[^\n,]{5,60})", body)
        score, stage_label, why = score_signal("now open", "just opened")
        leads.append(
            Lead(
                name=name,
                address=addr_m.group(1) if addr_m else city,
                city=city,
                signal_date=d.isoformat(),
                signal_type="now open",
                source="Berks County Eats",
                source_url="https://berkscountyeats.com/news/recently-opened/",
                stage=stage_label,
                score=score,
                why=why,
                notes=" ".join(body.split())[:240],
            )
        )
    return leads


def fetch_pa_dos_berks(start: date, end: date) -> tuple[list[Lead], str]:
    """PA open data refreshes monthly; may return nothing for the current month."""
    where = (
        f'shortcountyname="Berks" AND creationdate >= "{start.isoformat()}T00:00:00.000" '
        f'AND creationdate <= "{end.isoformat()}T23:59:59.000"'
    )
    params = urllib.parse.urlencode(
        {
            "$where": where,
            "$select": "business_name,creationdate,city,address_line1,typeofbusinessregistration",
            "$group": "business_name,creationdate,city,address_line1,typeofbusinessregistration",
            "$order": "creationdate DESC",
            "$limit": "2000",
        }
    )
    url = f"https://data.pa.gov/resource/xvd7-5r2c.json?{params}"
    try:
        raw = json.loads(fetch(url))
    except Exception as e:  # noqa: BLE001
        return [], f"PA DOS fetch failed: {e}"

    leads: list[Lead] = []
    for row in raw:
        name = row.get("business_name") or ""
        if not FOOD_WORDS.search(name):
            continue
        if NOISE_WORDS.search(name):
            continue
        d = parse_date((row.get("creationdate") or "")[:10])
        if not in_window(d, start, end):
            continue
        score, stage_label, why = score_signal("dos filing", "entity filing")
        leads.append(
            Lead(
                name=name,
                address=row.get("address_line1") or "",
                city=row.get("city") or "",
                signal_date=d.isoformat(),
                signal_type="PA DOS entity filing",
                source="PA Open Data (DOS)",
                source_url="https://data.pa.gov/resource/xvd7-5r2c.json",
                stage=stage_label,
                score=score,
                why=why,
                notes=row.get("typeofbusinessregistration") or "",
            )
        )
    note = ""
    if not raw:
        note = (
            "PA DOS open-data extract has no Berks rows in this window "
            "(dataset refreshes monthly; latest rows currently end ~2026-11-30)."
        )
    elif not leads:
        note = f"PA DOS returned {len(raw)} Berks filings in window; none matched food/restaurant name filter."
    return leads, note


def dedupe(leads: Iterable[Lead]) -> list[Lead]:
    seen: set[str] = set()
    out: list[Lead] = []
    for lead in sorted(leads, key=lambda x: (-x.score, x.signal_date), reverse=False):
        key = re.sub(r"[^a-z0-9]+", "", (lead.name + lead.address).lower())
        if key in seen:
            continue
        seen.add(key)
        out.append(lead)
    return sorted(out, key=lambda x: (-x.score, x.signal_date))


def run(days: int, out_prefix: Path) -> dict:
    end = date.today()
    start = end - timedelta(days=days - 1)
    meta_notes: list[str] = []
    all_leads: list[Lead] = []

    # BerksConnect (live, with local cache fallback)
    try:
        html = fetch("https://berksconnect.com/new-openings")
        text = html_to_text(html)
        bc = parse_berksconnect(text, start, end)
        all_leads.extend(bc)
        meta_notes.append(f"BerksConnect: {len(bc)} food/commercial signals in window")
    except Exception as e:  # noqa: BLE001
        cache = Path(__file__).resolve().parent / "cache" / "berksconnect-new-openings.txt"
        if cache.exists():
            bc = parse_berksconnect(cache.read_text(encoding="utf-8"), start, end)
            all_leads.extend(bc)
            meta_notes.append(
                f"BerksConnect live failed ({e}); used cache: {len(bc)} food/commercial signals"
            )
        else:
            meta_notes.append(f"BerksConnect error: {e}")

    # Berks County Eats
    cache_dir = Path(__file__).resolve().parent / "cache"
    try:
        soon_html = fetch("https://berkscountyeats.com/news/coming-soon/")
        soon = html_to_text(soon_html)
        (cache_dir / "coming-soon.txt").write_text(soon, encoding="utf-8")
    except Exception as e:  # noqa: BLE001
        cached = cache_dir / "coming-soon.txt"
        if cached.exists():
            soon = cached.read_text(encoding="utf-8")
            meta_notes.append(f"Coming-soon live failed ({e}); used cache")
        else:
            soon = ""
            meta_notes.append(f"Coming-soon error: {e}")
    try:
        opened = html_to_text(fetch("https://berkscountyeats.com/news/recently-opened/"))
    except Exception as e:  # noqa: BLE001
        opened = ""
        meta_notes.append(f"Recently-opened error: {e}")
    s_leads = parse_berkscountyeats_coming_soon(soon, start, end) if soon else []
    o_leads = parse_berkscountyeats_opened(opened, start, end) if opened else []
    all_leads.extend(s_leads)
    all_leads.extend(o_leads)
    meta_notes.append(
        f"Berks County Eats: {len(s_leads)} coming-soon + {len(o_leads)} opened in window"
    )

    dos_leads, dos_note = fetch_pa_dos_berks(start, end)
    all_leads.extend(dos_leads)
    if dos_note:
        meta_notes.append(dos_note)
    else:
        meta_notes.append(f"PA DOS: {len(dos_leads)} food-name filings in window")

    leads = dedupe(all_leads)
    early = [l for l in leads if l.score >= 70]
    mid = [l for l in leads if 40 <= l.score < 70]
    late = [l for l in leads if l.score < 40]

    payload = {
        "generated_at": datetime.now().astimezone().isoformat(),
        "window": {"start": start.isoformat(), "end": end.isoformat(), "days": days},
        "counts": {
            "total": len(leads),
            "early": len(early),
            "watch": len(mid),
            "late": len(late),
        },
        "notes": meta_notes,
        "leads": [asdict(l) for l in leads],
    }

    out_prefix.parent.mkdir(parents=True, exist_ok=True)
    json_path = out_prefix.with_suffix(".json")
    md_path = out_prefix.with_suffix(".md")
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    md_path.write_text(render_markdown(payload), encoding="utf-8")
    return payload


def render_markdown(payload: dict) -> str:
    w = payload["window"]
    lines = [
        f"# Berks restaurant / commercial lead radar",
        f"",
        f"Window: **{w['start']} → {w['end']}** ({w['days']} days)",
        f"Generated: {payload['generated_at']}",
        f"",
        f"Totals: {payload['counts']['total']} leads · "
        f"{payload['counts']['early']} early · "
        f"{payload['counts']['watch']} watch · "
        f"{payload['counts']['late']} late",
        f"",
        f"## Source notes",
    ]
    for n in payload["notes"]:
        lines.append(f"- {n}")
    lines += ["", "## Early (act now)", ""]
    early = [l for l in payload["leads"] if l["score"] >= 70]
    watch = [l for l in payload["leads"] if 40 <= l["score"] < 70]
    late = [l for l in payload["leads"] if l["score"] < 40]
    if not early:
        lines.append("_No early-stage signals in this window from connected sources._")
    for l in early:
        lines.append(format_lead_md(l))
    lines += ["", "## Watch", ""]
    if not watch:
        lines.append("_None._")
    for l in watch:
        lines.append(format_lead_md(l))
    lines += ["", "## Late (usually too late for fabricators)", ""]
    if not late:
        lines.append("_None._")
    for l in late:
        lines.append(format_lead_md(l))
    lines.append("")
    return "\n".join(lines)


def format_lead_md(l: dict) -> str:
    return (
        f"### {l['name']}  \n"
        f"**{l['signal_date']}** · score {l['score']} · `{l['stage']}` · {l['signal_type']}  \n"
        f"{l['address']}" + (f", {l['city']}" if l['city'] and l['city'] not in l['address'] else "") + "  \n"
        f"Why: {l['why']}  \n"
        f"Source: [{l['source']}]({l['source_url']})  \n"
        f"Notes: {l['notes']}\n"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Berks commercial/restaurant lead radar")
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent / "out" / "radar",
    )
    args = ap.parse_args()
    payload = run(args.days, args.out)
    print(json.dumps(payload["counts"], indent=2))
    print("notes:")
    for n in payload["notes"]:
        print("-", n)
    print(f"wrote {args.out.with_suffix('.json')} and {args.out.with_suffix('.md')}")
    print(f"leads: {len(payload['leads'])}")


if __name__ == "__main__":
    main()
