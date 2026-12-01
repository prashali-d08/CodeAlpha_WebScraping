# CodeAlpha Web Scraping Task

A Python web scraping project built to collect book catalog data across multiple pages and export it as a structured CSV dataset.

## Tools & Libraries Used
- **Python**
- **Requests** (HTTP requests)
- **BeautifulSoup4** (HTML parsing and data extraction)
- **Pandas** (tabular structuring and CSV export)

## What It Extracts
Scrapes the first 5 pages (100 records) from `books.toscrape.com` with the following fields:
- **Title**
- **Price**
- **Rating** (mapped from text ratings to numeric `1–5`)
- **Availability**
- **Page**

## Files Included
- `scraper.py` — Script that scrapes pages 1–5 and saves the output dataset.
- `books_scraped.csv` — Resulting dataset containing 100 scraped book entries.
