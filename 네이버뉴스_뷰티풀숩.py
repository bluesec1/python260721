import json
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


SEARCH_URL = "https://search.naver.com/search.naver"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )
}


def get_soup(url, params=None):
    response = requests.get(
        url,
        params=params,
        headers=HEADERS,
        timeout=10,
    )
    response.raise_for_status()
    response.encoding = response.apparent_encoding
    return BeautifulSoup(response.text, "html.parser")


def get_text(element):
    return " ".join(element.stripped_strings)


def collect_news_links(keyword, limit=10):
    soup = get_soup(
        SEARCH_URL,
        params={
            "where": "news",
            "query": keyword,
        },
    )

    articles = []
    seen_urls = set()

    title_selector = 'a.news_tit, a[data-heatmap-target=".tit"]'
    for title_element in soup.select(title_selector):
        url = title_element.get("href")
        title_span = title_element.select_one("span")
        title = get_text(title_span or title_element)

        if not url or not title or url in seen_urls:
            continue

        summary_element = title_element.find_next_sibling(
            "a",
            attrs={"data-heatmap-target": ".body"},
        )
        if summary_element is None:
            article_area = title_element.find_parent(class_="news_area")
            if article_area:
                summary_element = article_area.select_one(".dsc_wrap, p")

        summary = ""
        if summary_element:
            summary_span = summary_element.select_one("span")
            summary = get_text(summary_span or summary_element)

        articles.append(
            {
                "title": title,
                "url": urljoin(SEARCH_URL, url),
                "summary": summary,
            }
        )
        seen_urls.add(url)

        if len(articles) >= limit:
            break

    return articles


def extract_article_content(url):
    try:
        soup = get_soup(url)
    except requests.RequestException as error:
        print(f"기사 요청 실패: {url} ({error})")
        return ""

    body_selectors = (
        "#dic_area",
        "#newsct_article"
        "#articeBody",
        "article",
        ".article_body",
        ".article-body",
        ".news_article",
        ".news_view",
    )

    for selector in body_selectors:
        body_element = soup.select_one(selector)
        if body_element:
            for unwanted in body_element.select(
                "script, style, iframe, figure, .byline, .copyright"
            ):
                unwanted.decompose()

            body = get_text(body_element)
            if len(body) >= 100:
                return body

    return ""


def crawl_news(keyword, limit=10, delay=1):
    articles = collect_news_links(keyword, limit)

    for index, article in enumerate(articles, start=1):
        print(f"[{index}/{len(articles)}] {article['title']}")
        article["content"] = extract_article_content(article["url"])
        if not article["content"]:
            article["content"] = article["summary"]
        time.sleep(delay)

    return articles


if __name__ == "__main__":
    keyword = input("검색어: ").strip()
    articles = crawl_news(keyword, limit=10)

    with open("naver_news.json", "w", encoding="utf-8") as output_file:
        json.dump(articles, output_file, ensure_ascii=False, indent=2)

    print(f"{len(articles)}개 기사 저장 완료: naver_news.json")
