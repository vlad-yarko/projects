import asyncio
import aiohttp
from urllib import parse
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36'
}


async def get_static_data(url):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=HEADERS) as response:
                if response.status != 200:
                    print(f"HTTP {response.status} for {url}")
                    return []

                html_content = await response.text()
                soup = BeautifulSoup(html_content, 'html.parser')
                articles = soup.findAll('article', class_='p__item group')

                results = []
                for article in articles:
                    a_tag = article.find('a')
                    if a_tag and 'href' in a_tag.attrs:
                        article_url = f"https://kasta.ua{a_tag['href']}"
                        results.append(article_url)

                return results

    except Exception as e:
        print(f"Error fetching static data from {url}: {e}")
        return []


async def get_dynamic_data(url, scroll_count=3):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        try:
            context = await browser.new_context(
                user_agent=HEADERS['User-Agent'],
                viewport={'width': 1920, 'height': 1080}
            )
            page = await context.new_page()

            await page.goto(url, timeout=60000, wait_until='networkidle')

            article_urls = set()

            initial_articles = await page.query_selector_all('article.p__item.group a')
            for a in initial_articles:
                href = await a.get_attribute('href')
                if href and href.startswith("/uk/product/"):
                    article_urls.add(f"https://kasta.ua{href}")

            print(f"Found {len(article_urls)} products initially")

            for i in range(scroll_count):
                print(f"Scrolling... ({i + 1}/{scroll_count})")

                await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                await asyncio.sleep(2)

                await page.wait_for_timeout(3000)

                new_articles = await page.query_selector_all('article.p__item.group a')
                for a in new_articles:
                    href = await a.get_attribute('href')
                    if href and href.startswith("/uk/product/"):
                        article_urls.add(f"https://kasta.ua{href}")

                print(f"Total products found: {len(article_urls)}")

            return list(article_urls)

        except Exception as e:
            print(f"Error in dynamic scraping for {url}: {e}")
            return []
        finally:
            await browser.close()


async def get_all_dynamic_data(urls, scroll_count=3):
    if not urls:
        return []

    all_results = []
    for url in urls:
        print(f"\nProcessing: {url}")
        results = await get_dynamic_data(url, scroll_count)
        if results:
            all_results.extend(results)

        await asyncio.sleep(2)

    unique_results = list(set(all_results))
    return unique_results


async def main():
    try:
        search_term = input('Enter the product you want to find: ').strip()
        if not search_term:
            print("No search term provided. Exiting...")
            return

        base_url = 'https://kasta.ua/uk/search/'
        encoded_search = parse.quote(search_term)
        search_url = f"{base_url}?q={encoded_search}"

        print(f"\nSearching for: '{search_term}'")
        print(f"URL: {search_url}")

        print(f"\n--- Fetching static data ---")
        static_results = await get_static_data(search_url)

        if not static_results:
            print("No products found with static scraping. Trying dynamic scraping...")
            dynamic_results = await get_dynamic_data(search_url, scroll_count=5)
            final_results = dynamic_results
        else:
            print(f"Found {len(static_results)} products with static scraping")

            for i in static_results:
                print(f"{i}")

            if len(static_results) >= 24:
                print(f"\n--- Fetching dynamic data ---")
                dynamic_results = await get_dynamic_data(search_url, scroll_count=3)

                combined = list(set(static_results + dynamic_results))
                final_results = combined
                print(f"Total unique products after dynamic scraping: {len(final_results)}")

            else:
                final_results = static_results

        if final_results:
            print(f"\n=== FINAL RESULTS ===")
            print(f"Total products found: {len(final_results)}")

            for i in final_results:
                print(i)

            return final_results
        else:
            print("No products found for your search term.")
            return []

    except KeyboardInterrupt:
        print("\nScraping interrupted by user.")
        return []
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return []


if __name__ == "__main__":
    results = asyncio.run(main())