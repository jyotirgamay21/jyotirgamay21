
import os
import json
from pathlib import Path
from urllib.request import Request, urlopen
from collections import Counter
from html import escape
from datetime import datetime, timezone

USERNAME = "jyotirgamay21"
TOKEN = os.environ.get("GITHUB_TOKEN")

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "telemetry"

OUTPUT.mkdir(parents=True, exist_ok=True)

BG = "#030303"
CARD = "#120B06"
ORANGE = "#FF8C32"
GOLD = "#FFB364"
TEXT = "#C5A68D"
BORDER = "#77431F"


def api(path):

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Cosmic-Telemetry"
    }

    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"

    request = Request(
        f"https://api.github.com{path}",
        headers=headers
    )

    with urlopen(request, timeout=30) as response:
        return json.load(response)


def graphql(query):

    if not TOKEN:
        raise RuntimeError("GITHUB_TOKEN is required")

    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query}).encode(),
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "Cosmic-Telemetry"
        }
    )

    with urlopen(request, timeout=30) as response:
        result = json.load(response)

    if result.get("errors"):
        raise RuntimeError(result["errors"])

    return result["data"]


def svg_start(height):

    return f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="1000" height="{height}"
     viewBox="0 0 1000 {height}">
<rect width="1000" height="{height}"
      rx="16" fill="{BG}"/>
<g font-family="Arial, sans-serif">
"""


def text(x, y, value, size=20, color=TEXT,
         bold=False, anchor="start"):

    weight = "bold" if bold else "normal"

    return f"""
<text x="{x}" y="{y}" font-size="{size}"
      fill="{color}" font-weight="{weight}"
      text-anchor="{anchor}">
{escape(str(value))}
</text>
"""


def save(name, content):

    path = OUTPUT / name

    path.write_text(
        content + "</g></svg>",
        encoding="utf-8"
    )

    print(f"Generated: {path}")


def get_repositories():

    repositories = []
    page = 1

    while True:

        batch = api(
            f"/users/{USERNAME}/repos"
            f"?per_page=100&page={page}&type=owner"
        )

        if not batch:
            break

        repositories.extend(batch)

        if len(batch) < 100:
            break

        page += 1

    return repositories


def generate_statistics(user, repos, collection):

    metrics = [
        (
            "Contributions / Last Year",
            collection["contributionCalendar"]
                      ["totalContributions"]
        ),
        ("Public Repositories", user["public_repos"]),
        ("Repository Stars", sum(
            r["stargazers_count"] for r in repos
        )),
        ("Pull Requests / Last Year",
         collection["totalPullRequestContributions"]),
        ("Followers", user["followers"]),
        ("Issues / Last Year",
         collection["totalIssueContributions"])
    ]

    svg = svg_start(410)

    svg += text(
        500, 38, "GITHUB STATISTICS",
        24, GOLD, True, "middle"
    )

    for i, (label, value) in enumerate(metrics):

        x = 25 + (i % 3) * 320
        y = 65 + (i // 3) * 155

        svg += f"""
<rect x="{x}" y="{y}"
      width="310" height="140" rx="12"
      fill="{CARD}" stroke="{BORDER}"/>
"""

        svg += text(
            x + 155, y + 65,
            value, 38, GOLD, True, "middle"
        )

        svg += text(
            x + 155, y + 105,
            label, 17, TEXT, False, "middle"
        )

    svg += text(
        500, 392,
        "COSMIC TELEMETRY / GITHUB API",
        12, ORANGE, False, "middle"
    )

    save("github-stats.svg", svg)


def generate_languages(repos):

    languages = Counter()

    for repo in repos:

        if repo["fork"]:
            continue

        if repo["name"] == USERNAME:
            continue

        data = api(
            f"/repos/{USERNAME}/{repo['name']}/languages"
        )

        languages.update(data)

    total = sum(languages.values())
    top = languages.most_common(8)

    height = 120 + len(top) * 58

    svg = svg_start(height)

    svg += text(
        500, 38, "LANGUAGE DISTRIBUTION",
        24, GOLD, True, "middle"
    )

    if not total:
        svg += text(
            500, 85,
            "No public language data available",
            18, TEXT, False, "middle"
        )

    for i, (language, count) in enumerate(top):

        percent = count / total * 100
        y = 75 + i * 58

        svg += text(35, y + 16, language, 18)

        svg += f"""
<rect x="210" y="{y}"
      width="650" height="20" rx="10"
      fill="#301B0E"/>

<rect x="210" y="{y}"
      width="{650 * percent / 100}"
      height="20" rx="10"
      fill="{ORANGE}"/>
"""

        svg += text(
            955, y + 16,
            f"{percent:.1f}%",
            18, GOLD, True, "end"
        )

    svg += text(
        500, height - 20,
        "PUBLIC REPOSITORIES / LANGUAGE BYTES",
        12, ORANGE, False, "middle"
    )

    save("languages.svg", svg)


def generate_activity(calendar):

    days = [
        day
        for week in calendar["weeks"]
        for day in week["contributionDays"]
    ][-30:]

    svg = svg_start(330)

    svg += text(
        500, 38,
        "CONTRIBUTION ACTIVITY",
        24, GOLD, True, "middle"
    )

    maximum = max(
        [day["contributionCount"] for day in days] + [1]
    )

    for y in [80, 125, 170, 215, 260]:

        svg += f"""
<line x1="40" y1="{y}"
      x2="960" y2="{y}"
      stroke="{BORDER}"
      stroke-opacity="0.5"
      stroke-dasharray="4 5"/>
"""

    for i, day in enumerate(days):

        count = day["contributionCount"]
        height = count / maximum * 180
        x = 45 + i * 30.5

        svg += f"""
<rect x="{x}" y="{260 - max(height, 2)}"
      width="19" height="{max(height, 2)}"
      rx="3" fill="{ORANGE}">
<title>{day['date']}: {count} contributions</title>
</rect>
"""

        if count:
            svg += text(
                x + 9.5, 252 - height,
                count, 11, GOLD, False, "middle"
            )

    svg += text(
        500, 292,
        "LAST 30 DAYS OF CODING ACTIVITY",
        14, TEXT, False, "middle"
    )

    svg += text(
        500, 315,
        f"Total: {sum(d['contributionCount'] for d in days)} contributions",
        14, GOLD, True, "middle"
    )

    save("activity.svg", svg)


def main():

    print("Initializing Cosmic Telemetry...")

    user = api(f"/users/{USERNAME}")
    repos = get_repositories()

    query = """
    {
      user(login: "%s") {
        contributionsCollection {
          totalPullRequestContributions
          totalIssueContributions
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
              }
            }
          }
        }
      }
    }
    """ % USERNAME

    data = graphql(query)

    collection = data["user"]["contributionsCollection"]

    generate_statistics(user, repos, collection)

    generate_languages(repos)

    generate_activity(
        collection["contributionCalendar"]
    )

    print("\nCOSMIC TELEMETRY COMPLETE")
    print(datetime.now(timezone.utc).isoformat())


if __name__ == "__main__":
    main()
