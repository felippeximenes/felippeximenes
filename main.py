#!/usr/bin/env python3
"""
Generates assets/hero.svg for the felippeximenes/felippeximenes profile README
with live numbers from the GitHub API (all-time commits, public repos, year
joined). Runs on a schedule via GitHub Actions (.github/workflows/main.yml),
authenticated with a Personal Access Token stored as the ACCESS_TOKEN secret.

Local preview without a token:  python main.py --demo
"""

import os
import sys
from datetime import datetime, timezone

from design import content as K
from design import midnight as M

USERNAME = os.environ.get("GH_USERNAME", "felippeximenes")
OUT = "assets/hero.svg"

BASE_QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) { totalCount }
  }
}
"""

YEAR_QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      totalCommitContributions
      restrictedContributionsCount
    }
  }
}
"""


def gql(query, variables, token):
    import requests

    r = requests.post(
        "https://api.github.com/graphql",
        json={"query": query, "variables": variables},
        headers={"Authorization": f"bearer {token}"},
        timeout=30,
    )
    r.raise_for_status()
    data = r.json()
    if "errors" in data:
        raise RuntimeError(data["errors"])
    return data["data"]["user"]


def fetch_total_commits(created, token):
    now = datetime.now(timezone.utc)
    total = 0
    for year in range(created.year, now.year + 1):
        start = max(created, datetime(year, 1, 1, tzinfo=timezone.utc))
        end = min(now, datetime(year, 12, 31, 23, 59, 59, tzinfo=timezone.utc))
        cc = gql(YEAR_QUERY, {"login": USERNAME, "from": start.isoformat(), "to": end.isoformat()}, token)[
            "contributionsCollection"
        ]
        total += cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    return total


def live_stats():
    token = os.environ.get("ACCESS_TOKEN")
    if not token:
        sys.exit("ACCESS_TOKEN env var is required (a GitHub PAT with 'read:user' scope). Use --demo to preview.")
    base = gql(BASE_QUERY, {"login": USERNAME}, token)
    created = datetime.fromisoformat(base["createdAt"].replace("Z", "+00:00"))
    commits = fetch_total_commits(created, token)
    return [
        (f"{commits:,}", "commits"),
        (str(base["repositories"]["totalCount"]), "repositories"),
        (str(created.year), "building since"),
    ]


def main():
    if "--demo" in sys.argv:
        stats = [("2,135", "commits"), ("43", "repositories"), ("2023", "building since")]
    else:
        try:
            stats = live_stats()
        except Exception as exc:  # noqa: BLE001 - keep the current hero instead of failing the run
            print(f"::warning::Could not fetch live stats, keeping current {OUT}: {exc}")
            return
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(M.hero(K.HERO, stats))
    print(f"{OUT} written:", stats)


if __name__ == "__main__":
    main()
