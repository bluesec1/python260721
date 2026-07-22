#db1.py
import sqlite3

#연결객체 생성
conn = sqlite3.connect('c:\\work\\sample.db')  # 영구적으로 데이터베이스 생성
#커서 객체 생성
cur = conn.cursor()
# 테이블 생성
cur.execute("CREATE TABLE PhoneBook (name text, phoneNum text)")

#1건 입력
cur.execute("INSERT INTO PhoneBook VALUES ('홍길동', '010-1234-5678')")

#입력 파라메터 처리
name = "전우치"
phoneNum = "010-9876-5432"
cur.execute("INSERT INTO PhoneBook VALUES (?, ?)", (name, phoneNum))
#여러건 입력
data = [("이순신", "010-1111-2222"), ("강감찬", "010-3333-4444"), ("을지문덕", "010-5555-6666")]
cur.executemany("INSERT INTO PhoneBook VALUES (?, ?)", data)
#검색
cur.execute("SELECT * FROM PhoneBook;")
#검색결과 출력
for row in cur:
    print(row)
#쓰기작업 완료
conn.commit()
conn.close()
