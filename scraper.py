import requests
from urllib.robotparser import RobotFileParser

# Website URL
BASE_URL = "https://listedstartups.com"

# Check robots.txt
robots_url = BASE_URL + "/robots.txt"

robot = RobotFileParser()

robots_response = requests.get(robots_url, timeout=15)
robots_response.raise_for_status()

robot.parse(robots_response.text.splitlines())

# Check permission
allowed = robot.can_fetch("*", BASE_URL + "/api/listings")

if allowed:
    print("permission:", allowed)
    print("Robots.txt: API path is allowed")
    print("Permission Check Completed")
    print("Scraper Project Started")
    import csv
    import time

    url = BASE_URL + "/api/listings"

    params = {
        "listing_type": "company",
        "limit": 5,
        "view": "compact",
        "sort": "alpha"
    }

    startups = []
    cursor = None

    while len(startups) < 50:

        if cursor:
            params["cursor"] = cursor

        response = requests.get(url, params=params, timeout=20)
        response.raise_for_status()

        data = response.json()

        for startup in data["listings"]:
            startups.append({
                "name": startup.get("name", ""),
                "website": startup.get("url", ""),
                "sector": ", ".join(startup.get("categories", []))
            })

            if len(startups) >= 50:
                break

        cursor = data.get("next_cursor")

        if not cursor or not data.get("has_more"):
            break

        time.sleep(1)

    with open("startups.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "website", "sector"]
        )

        writer.writeheader()
        writer.writerows(startups)

    print("Total startups collected:", len(startups))
    print("CSV file saved successfully!")
else:
    print("permission:", allowed)
    print("Robots.txt: API path is disallowed")
    print("Scraping stopped due to permission")