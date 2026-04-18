from playwright.sync_api import sync_playwright
import argparse
from parsertool import ParsePage
from pathlib import Path
import storer
import normalizer

parser = argparse.ArgumentParser(usage="python browser.py <format> <output>")

parser.add_argument("--format", type=str, default="both")
parser.add_argument("--no_headless", action="store_true")
parser.add_argument("--max_pages", type=int, default=None)

args = parser.parse_args()

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR_JSON = BASE_DIR / "output" / "output.json"
OUTPUT_DIR_JSON.parent.mkdir(parents=True, exist_ok=True)

OUTPUT_DIR_CSV = BASE_DIR / "output" / "output.csv"
OUTPUT_DIR_CSV.parent.mkdir(parents=True, exist_ok=True)

ERROR_DIR = BASE_DIR / "output" / "errors.json"
ERROR_DIR.parent.mkdir(parents=True, exist_ok=True)

noheadless = args.no_headless
format = args.format
max_pages = args.max_pages

def dismiss_popup(page, selector):
    try:
        popup = page.locator(selector)
        popup.wait_for(state="visible", timeout=3000)
        popup.click()
    except Exception:
        pass

def block_resources(route):
    if route.request.resource_type in ["image", "stylesheet", "font", "media"]:
        route.abort()
    else:
        route.continue_()

def print_summary(normalizeddata, errordata):
    print("--- Summary ---")
    print(f"Items extracted: {len(normalizeddata)}")
    print(f"Error Count: {len(errordata)}")

def Browser(retries: int=3):
    with sync_playwright() as pw:
        if noheadless:
            browser = pw.chromium.launch(headless=False)
        else:
            browser = pw.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        page.route("**/*", block_resources)
        page.goto("https://quotes.toscrape.com/js/", wait_until="load")

        htmllist = []

        print("Getting Page Data...")
        running = True
        pagecount = 1
        try:
            while running:
                for attempt in range(1, retries + 1):
                    try:
                        page.locator(".quote").first.wait_for(state="visible", timeout=10000)
                        htmllist.append(page.content())
                        next_button = page.get_by_role("link", name="Next")
                        if next_button.is_visible():
                            next_button.click()
                            page.wait_for_load_state("load")
                        else:
                            running = False
                            break
                        if max_pages:
                            if pagecount >= max_pages:
                                running = False
                                break

                        pagecount += 1

                        break
                    
                    except Exception as e:
                        print(f"Attempt {attempt} Failed because: {e}")
                else:
                    running = False
        finally:
            page.close()
            context.close()
            browser.close()
        
        return htmllist
    
if __name__ == "__main__":
    parseddata = ParsePage(Browser())

    normalizeddata = normalizer.Normalize(parseddata=parseddata)
    errordata = normalizer.Validate(parseddata=normalizeddata)
    if "json" in format:
        storer.StoreJson(OUTPUT_DIR_JSON, normalizeddata)
    elif "csv" in format:
        storer.StoreCsv(OUTPUT_DIR_CSV, normalizeddata)
    else:
        storer.StoreJson(OUTPUT_DIR_JSON, normalizeddata)
        storer.StoreCsv(OUTPUT_DIR_CSV, normalizeddata)
    if errordata:
        storer.StoreError(ERROR_DIR, errordata)
    print_summary(normalizeddata=normalizeddata, errordata=errordata)
    


