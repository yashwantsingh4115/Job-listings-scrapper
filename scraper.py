"""Scrape job listings from the Fake Python Jobs site into a CSV file."""

import csv
import sys
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://realpython.github.io/fake-jobs/"
OUTPUT_FILE = "jobs.csv"
FIELDS = ["title", "company", "location", "url"]
MISSING = "N/A"


def fetch_page(url):
    """Download a page and return its HTML."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    response.encoding = "utf-8"
    return response.text


def get_text(card, selector):
    """Return the stripped text of the first match, or MISSING."""
    element = card.select_one(selector)
    if element is None:
        return MISSING
    return element.get_text(strip=True) or MISSING


def get_detail_url(card):
    """Return the absolute URL of the card's "Apply" link, or MISSING."""
    for link in card.select("a.card-footer-item[href]"):
        if link.get_text(strip=True).lower() == "apply":
            return urljoin(BASE_URL, link["href"])
    return MISSING


def parse_jobs(html):
    """Extract one dictionary per job card."""
    soup = BeautifulSoup(html, "html.parser")
    return [
        {
            "title": get_text(card, "h2.title"),
            "company": get_text(card, "h3.company"),
            "location": get_text(card, "p.location"),
            "url": get_detail_url(card),
        }
        for card in soup.select("div.card-content")
    ]


def save_to_csv(jobs, path):
    """Write the jobs to a CSV file with a header row."""
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(jobs)


def main():
    try:
        html = fetch_page(BASE_URL)
    except requests.RequestException as error:
        sys.exit(f"Could not fetch {BASE_URL}: {error}")

    jobs = parse_jobs(html)
    if not jobs:
        sys.exit("No job listings found. The page layout may have changed.")

    save_to_csv(jobs, OUTPUT_FILE)
    print(f"Saved {len(jobs)} jobs to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
