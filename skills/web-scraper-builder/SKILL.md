---
name: web-scraper-builder
description: Build web scrapers to extract data from websites. Use when the user needs to scrape web pages, extract structured data, or automate data collection.
---

# Web Scraper Builder

Extract data from websites using various scraping techniques.

## Cheerio (Node.js - Static HTML)

```javascript
import axios from 'axios';
import * as cheerio from 'cheerio';

async function scrapeProducts(url) {
  const { data } = await axios.get(url);
  const $ = cheerio.load(data);

  const products = [];

  $('.product-card').each((index, element) => {
    const product = {
      name: $(element).find('.product-name').text().trim(),
      price: $(element).find('.price').text().trim(),
      rating: $(element).find('.rating').attr('data-rating'),
      url: $(element).find('a').attr('href'),
    };
    products.push(product);
  });

  return products;
}

// Scrape multiple pages
async function scrapeAllPages(baseUrl, totalPages) {
  const allProducts = [];

  for (let page = 1; page <= totalPages; page++) {
    const url = `${baseUrl}?page=${page}`;
    const products = await scrapeProducts(url);
    allProducts.push(...products);

    // Be polite - add delay
    await new Promise(r => setTimeout(r, 1000));
  }

  return allProducts;
}
```

## Puppeteer (JavaScript-rendered pages)

```javascript
import puppeteer from 'puppeteer';

async function scrapeWithPuppeteer(url) {
  const browser = await puppeteer.launch({ headless: 'new' });
  const page = await browser.newPage();

  // Set user agent
  await page.setUserAgent('Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/91.0');

  await page.goto(url, { waitUntil: 'networkidle2' });

  // Wait for content to load
  await page.waitForSelector('.product-list');

  // Scroll to load lazy content
  await page.evaluate(async () => {
    await new Promise((resolve) => {
      let totalHeight = 0;
      const distance = 100;
      const timer = setInterval(() => {
        window.scrollBy(0, distance);
        totalHeight += distance;
        if (totalHeight >= document.body.scrollHeight) {
          clearInterval(timer);
          resolve();
        }
      }, 100);
    });
  });

  // Extract data
  const products = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('.product')).map(el => ({
      name: el.querySelector('.name')?.textContent,
      price: el.querySelector('.price')?.textContent,
    }));
  });

  await browser.close();
  return products;
}
```

## Python (BeautifulSoup)

```python
import requests
from bs4 import BeautifulSoup
import time

def scrape_products(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/91.0'
    }
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    products = []
    for item in soup.select('.product-card'):
        product = {
            'name': item.select_one('.product-name').text.strip(),
            'price': item.select_one('.price').text.strip(),
            'url': item.select_one('a')['href'],
        }
        products.append(product)

    return products

# With retry logic
def scrape_with_retry(url, max_retries=3):
    for attempt in range(max_retries):
        try:
            return scrape_products(url)
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            time.sleep(2 ** attempt)  # Exponential backoff
```

## Best Practices

| Practice | Description |
|----------|-------------|
| Respect robots.txt | Check before scraping |
| Rate limiting | Add delays between requests |
| User-Agent | Set realistic user agent |
| Error handling | Handle timeouts, 403s, etc. |
| Caching | Cache results when possible |
| Legal | Check terms of service |

## Handling Pagination

```javascript
async function scrapeWithPagination(baseUrl) {
  let page = 1;
  let hasMore = true;
  const allData = [];

  while (hasMore) {
    const data = await scrapePage(`${baseUrl}?page=${page}`);
    allData.push(...data);

    hasMore = data.length > 0;
    page++;
    await sleep(1000);
  }

  return allData;
}
```
