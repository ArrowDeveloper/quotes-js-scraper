# Quotes-JS-Scraper

This repository contains a simple web scraper that uses playwright for browser automation and JS loading. 
The project was built for learning web automation for JS loaded web pages and is hard coded for https://quotes.toscrape.com/js/

---

## Features

* Usage of argparse, and multiple optional flags for ease of use
* Saves the output to both json and CSV, and creates output directory
* Use of playwright for browser automation with basic pagnation, error handling and retry logic
* Network interception to block unnecessary resources
* Popup dismiss function (Not used currently in the program due to lack of popups and to enhance performance)

## Project Structure
```
quotes-js-scraper/
browser.py       # CLI entry point, browser setup, navigation, pagination
parsertool.py    # HTML parsing with BeautifulSoup
normalizer.py    # Data normalization and validation
storer.py        # JSON and CSV output
```
### Requirements

```bash
pip install playwright beautifulsoup4 lxml
playwright install
```

### Usage

```bash
python browser.py
```

### Optional Flags

| Flag             | Description                                      | Default  |
|------------------|--------------------------------------------------|----------|
| `--format`       | Output format: `json`, `csv`, or `both`          | `both`   |
| `--max_pages`    | Limit number of pages to scrape                  | All      |
| `--no_headless`  | Run browser in visible mode                      | Headless |
