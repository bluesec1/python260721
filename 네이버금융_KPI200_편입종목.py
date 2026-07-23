from urllib.parse import urljoin

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
import requests
from bs4 import BeautifulSoup


ENTRY_URL = "https://finance.naver.com/sise/entryJongmok.naver"
BASE_URL = "https://finance.naver.com"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    )
}


def get_soup(page=1):
    response = requests.get(
        ENTRY_URL,
        params={
            "type": "KPI200",
            "page": page,
        },
        headers=HEADERS,
        timeout=10,
    )
    response.raise_for_status()
    response.encoding = "euc-kr"
    return BeautifulSoup(response.text, "html.parser")


def get_text(element):
    return " ".join(element.stripped_strings)


def crawl_kpi200_stocks(page=1):
    soup = get_soup(page)
    table = soup.select_one("table.type_1")

    if table is None:
        raise RuntimeError("편입종목 표를 찾지 못했습니다.")

    stocks = []
    for row in table.select("tr"):
        name_cell = row.select_one("td.ctg")
        cells = row.select("td")

        if name_cell is None or len(cells) < 7:
            continue

        name_link = name_cell.select_one("a")
        stock_name = get_text(name_link or name_cell)
        stock_url = urljoin(BASE_URL, name_link.get("href", "")) if name_link else ""

        stocks.append(
            {
                "종목명": stock_name,
                "종목코드": name_link["href"].split("code=")[-1]
                if name_link and "code=" in name_link.get("href", "")
                else "",
                "현재가": get_text(cells[1]),
                "전일비": get_text(cells[2]),
                "등락률": get_text(cells[3]),
                "거래량": get_text(cells[4]),
                "거래대금(백만)": get_text(cells[5]),
                "시가총액(억)": get_text(cells[6]),
                "상세주소": stock_url,
            }
        )

    return stocks


def crawl_kpi200_pages(start_page=1, end_page=20):
    stocks = []
    seen_codes = set()

    for page in range(start_page, end_page + 1):
        page_stocks = crawl_kpi200_stocks(page)
        print(f"{page}/{end_page}페이지 수집 완료: {len(page_stocks)}개")

        for stock in page_stocks:
            stock_code = stock["종목코드"]
            if stock_code and stock_code in seen_codes:
                continue

            stocks.append(stock)
            if stock_code:
                seen_codes.add(stock_code)

    return stocks


def save_excel(stocks, filename="kospi200.xlsx"):
    if not stocks:
        return

    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "KOSPI200 편입종목"

    headers = list(stocks[0].keys())
    worksheet.append(headers)

    for stock in stocks:
        worksheet.append([stock[header] for header in headers])

    header_fill = PatternFill(fill_type="solid", fgColor="1F4E78")
    for cell in worksheet[1]:
        cell.font = Font(color="FFFFFF", bold=True)
        cell.fill = header_fill

    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions

    for column_cells in worksheet.columns:
        column_letter = column_cells[0].column_letter
        max_length = max(len(str(cell.value or "")) for cell in column_cells)
        worksheet.column_dimensions[column_letter].width = min(max_length + 2, 45)

    workbook.save(filename)


if __name__ == "__main__":
    stocks = crawl_kpi200_pages(start_page=1, end_page=20)

    for rank, stock in enumerate(stocks, start=1):
        print(
            f"{rank:2d}위 {stock['종목명']} | "
            f"현재가 {stock['현재가']} | "
            f"등락률 {stock['등락률']}"
        )

    save_excel(stocks)
    print(f"\n{len(stocks)}개 종목을 kospi200.xlsx에 저장했습니다.")
