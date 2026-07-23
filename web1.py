#웹크롤링
from bs4 import BeautifulSoup

#페이지를 로딩(rt: read text)
page = open("Chap09_test.html", "rt", encoding="utf-8")
#검색이 용아헌 갹체
soup = BeautifulSoup(page, "html.parser")
print(soup.prettify())  # HTML 문서를 보기 좋게 출력
#<p> 태그를 몽땅 검색
#print(soup.find_all("p"))#리스트 반환
#print(soup.find("p"))#첫번째 <p> 태그만 검색
#<p class="outer-text"> 태그만 검색
#print(soup.find_all("p", class_="outer-text"))  # class 속성이 outer인 <p> 태그만 검색
#print(soup.find_all("p", attrs={"class": "outer-text"}))  # 첫 번째 <p> 태그의 텍스트만 검색

#태그 내부에 문자열만 추출
#<p>  문자열  </p>
f = open("output.txt", "w", encoding="utf-8")
for item in soup.find_all("p"):
    title = item.text.strip()  # 문자열 양쪽 공백 제거
    #치환
    title = title.replace("\n", "")  # 개행 문자 제거
    print(title)
    f.write(title + "\n")  # 파일에 저장

    
f.close()  # 파일 닫기

