"""제품 데이터 100개를 생성해 ProductList.xlsx로 저장하는 스크립트
사용법:
    python generate_products.py
필요 패키지: openpyxl
"""

from openpyxl import Workbook
import random
from pathlib import Path

OUTPUT = Path(r"C:\work\ProductList.xlsx")
NUM_PRODUCTS = 100

PRODUCT_TYPES = ["TV", "냉장고", "세탁기", "에어컨", "노트북", "스마트폰", "태블릿", "스피커", "카메라", "청소기"]
BRANDS = ["삼성", "LG", "애플", "소니", "샤오미", "파나소닉", "다이슨", "필립스"]


def generate_products(n: int):
    for i in range(1, n + 1):
        pid = f"P{i:04d}"
        name = f"{random.choice(BRANDS)} {random.choice(PRODUCT_TYPES)} {random.randint(100,999)}"
        price = random.randint(50000, 2000000)  # 가격: 50,000 ~ 2,000,000
        qty = random.randint(1, 100)
        yield (pid, name, price, qty)


def save_to_excel(products, path: Path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Products"
    ws.append(["제품ID", "제품명", "가격", "수량"])

    for p in products:
        ws.append(list(p))

    wb.save(path)


def main():
    products = list(generate_products(NUM_PRODUCTS))
    save_to_excel(products, OUTPUT)
    print(f"저장 완료: {OUTPUT}")


if __name__ == "__main__":
    main()
