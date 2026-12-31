# Python Job Listings Scraper

Collects job title, company, location and detail page URL from
[Fake Python Jobs](https://realpython.github.io/fake-jobs/) and saves them to `jobs.csv`.

Project page: https://roadmap.sh/projects/job-listings-scraper

## Run

Requires Python 3.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scraper.py
```

## Edge cases

- A missing or empty field is saved as `N/A`.
- Network and HTTP errors end the script with a message.
- If no listings are found, no CSV is written.
