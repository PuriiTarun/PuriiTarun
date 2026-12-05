"""Generate the original-layout streak card from GitHub's own contribution data."""
import argparse
import calendar
import datetime as dt
import json
import os
import re
import urllib.request
import urllib.error
from html import escape
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "assets" / "activity.template.svg"
OUTPUT = ROOT / "assets" / "activity.svg"
USER = "PuriiTarun"
QUERY = """query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    createdAt
    contributionsCollection(from: $from, to: $to) {
      contributionYears
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}"""
ONE = dt.timedelta(days=1)

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def request(url, token=None, payload=None):
    # Only fixed GitHub endpoints are used. Never forward a token on redirects.
    if not (url.startswith("https://api.github.com/") or
            url.startswith("https://github.com/users/" + USER + "/contributions?")):
        raise ValueError("Unexpected endpoint")
    headers = {"User-Agent": "GitHub-profile-contribution-card", "Accept": "application/json" if url.startswith("https://api.github.com/") else "text/html"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=25) as response:
        body = response.read(2_000_001)
    if len(body) > 2_000_000:
        raise ValueError("Contribution response too large")
    return body.decode("utf-8")

def day_range(start, end):
    return [start + dt.timedelta(days=i) for i in range((end-start).days+1)]

def validate_days(days, start, end, created, total=None):
    expected = set(day_range(max(start, created), end))
    if not expected.issubset(days):
        raise ValueError("Incomplete contribution calendar")
    selected = {day: count for day, count in days.items() if start <= day <= end}
    if any(type(n) is not int or not 0 <= n <= 1_000_000 for n in selected.values()):
        raise ValueError("Invalid daily count")
    if total is not None and sum(selected.values()) != total:
        raise ValueError("Calendar total mismatch")
    return selected

def graphql_year(year, today, token):
    start = dt.date(year, 1, 1)
    end = min(dt.date(year, 12, 31), today)
    payload = {"query": QUERY, "variables": {"login": USER, "from": start.isoformat()+"T00:00:00Z", "to": end.isoformat()+"T23:59:59Z"}}
    data = json.loads(request("https://api.github.com/graphql", token, payload))
    if data.get("errors") or not data.get("data", {}).get("user"):
        raise ValueError("GitHub GraphQL calendar unavailable")
    user = data["data"]["user"]
    created = dt.date.fromisoformat(user["createdAt"][:10])
    collection = user["contributionsCollection"]
    graph = collection["contributionCalendar"]
    days = {}
    for week in graph["weeks"]:
        for item in week["contributionDays"]:
            date = dt.date.fromisoformat(item["date"])
            if date in days:
                raise ValueError("Duplicate calendar date")
            days[date] = item["contributionCount"]
    return created, collection.get("contributionYears", []), validate_days(days, start, end, created, graph["totalContributions"])

class PublicCalendar(HTMLParser):
    """Match GitHub calendar cells to their accessible tooltips."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.cells = {}
        self.direct = {}
        self.tips = {}
        self.target = None
        self.parts = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "data-date" in a and "ContributionCalendar-day" in a.get("class", "").split():
            day = dt.date.fromisoformat(a["data-date"])
            if "id" in a:
                self.cells[a["id"]] = day
            if "data-count" in a:
                self.direct[day] = int(a["data-count"])
        if tag == "tool-tip" and a.get("for"):
            self.target = a["for"]
            self.parts = []

    def handle_data(self, data):
        if self.target is not None:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "tool-tip" and self.target is not None:
            self.tips[self.target] = " ".join(self.parts).strip()
            self.target = None

    def counts(self):
        counts = dict(self.direct)
        for target, day in self.cells.items():
            label = self.tips.get(target, "")
            match = re.match(r"^(No|[0-9,]+) contributions?\b", label, re.I)
            if match:
                value = match.group(1)
                count = 0 if value.lower() == "no" else int(value.replace(",", ""))
                if day in counts and counts[day] != count:
                    raise ValueError("Conflicting public calendar count")
                counts[day] = count
        return counts

def public_year(year, today, created):
    start = dt.date(year, 1, 1)
    end = min(dt.date(year, 12, 31), today)
    parser = PublicCalendar()
    parser.feed(request(f"https://github.com/users/{USER}/contributions?from={start}&to={end}"))
    return validate_days(parser.counts(), start, end, created)

def collect(today, token):
    if token:
        try:
            created, years, days = graphql_year(today.year, today, token)
            first = min([created.year, today.year] + [int(y) for y in years])
            if not 1970 <= first <= today.year:
                raise ValueError("Invalid account history")
            for year in range(first, today.year):
                _, _, older = graphql_year(year, today, token)
                days.update(older)
            return days, "GitHub GraphQL"
        except (ValueError, KeyError, TypeError, OSError):
            print("GraphQL unavailable or incomplete; checking the public GitHub calendar.")
    created = dt.date.fromisoformat(json.loads(request("https://api.github.com/users/"+USER))["created_at"][:10])
    if not 1970 <= created.year <= today.year:
        raise ValueError("Invalid account history")
    days = {}
    for year in range(created.year, today.year+1):
        days.update(public_year(year, today, created))
    return days, "GitHub public contribution calendar"

def stats(days, today):
    dates = sorted(days)
    if not dates or dates[-1] != today:
        raise ValueError("Missing current calendar date")
    if dates != day_range(dates[0], today):
        raise ValueError("Missing dates in contribution history")
    first = next((d for d in dates if days[d] > 0), None)
    if first is None:
        raise ValueError("No contributions in calendar")
    longest = (0, today, today)
    current = (0, today, today)
    for day in dates:
        if days[day] > 0:
            current = (current[0]+1, current[1] if current[0] else day, day)
            if current[0] > longest[0]:
                longest = current
        elif day != today:
            current = (0, today, today)
    return {"total":sum(days.values()), "first":first.isoformat(),
            "current":current[0], "current_start":current[1].isoformat(), "current_end":current[2].isoformat(),
            "longest":longest[0], "longest_start":longest[1].isoformat(), "longest_end":longest[2].isoformat(),
            "today":today.isoformat(), "last_year":sum(n for d,n in days.items() if d >= today-dt.timedelta(days=364))}

def formatted(date, year):
    d = dt.date.fromisoformat(date)
    value = f"{calendar.month_abbr[d.month]} {d.day}"
    return value if d.year == year else f"{value}, {d.year}"

def date_range(start, end, year):
    a,b = formatted(start,year), formatted(end,year)
    return a if a == b else a+" - "+b

def split_range(value):
    # Original template uses 27 characters per date line at 495px.
    if len(value) > 27 and " - " in value:
        a,b = value.split(" - ",1)
        return "<tspan x='0' dy='0'>"+escape(a)+"</tspan><tspan x='0' dy='16'>- "+escape(b)+"</tspan>"
    return escape(value)

def render(metrics, template=None):
    template = TEMPLATE.read_text(encoding="utf-8") if template is None else template
    year = dt.date.fromisoformat(metrics["today"]).year
    values = {
        "TOTAL": f'{int(metrics["total"]):,}', "TOTAL_RANGE": split_range(formatted(metrics["first"],year)+" - Present"),
        "CURRENT": f'{int(metrics["current"]):,}', "CURRENT_RANGE": split_range(date_range(metrics["current_start"],metrics["current_end"],year)),
        "LONGEST": f'{int(metrics["longest"]):,}', "LONGEST_RANGE": split_range(date_range(metrics["longest_start"],metrics["longest_end"],year)),
    }
    for key,value in values.items():
        placeholder = "@"+key+"@"
        if template.count(placeholder) != 1:
            raise ValueError("Invalid card template")
        template = template.replace(placeholder,value)
    return template

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Verify data and render without publishing")
    parser.add_argument("--from-verified", action="store_true", help="Render verified workflow metrics only")
    args = parser.parse_args()
    if args.from_verified:
        metrics = json.loads(os.environ["VERIFIED_METRICS"])
        if not isinstance(metrics, dict) or set(metrics) != {"total","first","current","current_start","current_end","longest","longest_start","longest_end","today","last_year"}:
            raise ValueError("Invalid verified metrics")
        for key in ("total","current","longest","last_year"):
            if type(metrics[key]) is not int or not 0 <= metrics[key] <= 100_000_000:
                raise ValueError("Invalid verified count")
        for key in ("first","current_start","current_end","longest_start","longest_end","today"):
            if not isinstance(metrics[key], str) or dt.date.fromisoformat(metrics[key]).isoformat() != metrics[key]:
                raise ValueError("Invalid verified date")
        if metrics["today"] != dt.datetime.now(dt.timezone.utc).date().isoformat() or not 0 <= metrics["current"] <= metrics["longest"] <= metrics["total"] or not 0 <= metrics["last_year"] <= metrics["total"]:
            raise ValueError("Inconsistent or stale verified metrics")
        source = "Verified read-only job"
    else:
        today = dt.datetime.now(dt.timezone.utc).date()
        days,source = collect(today, os.environ.get("GH_TOKEN"))
        metrics = stats(days,today)
    svg = render(metrics)
    print("Activity data source:", source)
    print("ACTIVITY_METRICS="+json.dumps(metrics,sort_keys=True))
    if args.check and os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
            out.write("metrics="+json.dumps(metrics,sort_keys=True,separators=(",",":"))+"\n")
    if not args.check:
        OUTPUT.write_text(svg,encoding="utf-8")

if __name__ == "__main__":
    main()
