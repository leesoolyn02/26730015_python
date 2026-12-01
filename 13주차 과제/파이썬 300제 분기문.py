#101
bool

#102
False

#103
True

#104
True

#105
True

#106
print(3 >= 4)

#107
아무것도 출력되지 않는다.

#108
Hi, there.

#109
1
2
4

#110
3
5

#111
text = input("입력: ")
print(text * 2)

#112
num = int(input("숫자를 입력하세요: "))
print(num + 10)

#113
num = int(input())

if num % 2 == 0:
    print("짝수")
else:
    print("홀수")

#114
num = int(input("입력값: ")) + 20

if num > 255:
    print("출력값:", 255)
else:
    print("출력값:", num)

#115
num = int(input("입력값: ")) - 20

if num < 0:
    print("출력값:", 0)
elif num > 255:
    print("출력값:", 255)
else:
    print("출력값:", num)

#116
time = input("현재시간: ")

if time[-2:] == "00":
    print("정각 입니다.")
else:
    print("정각이 아닙니다.")

#117
fruit = ["사과", "포도", "홍시"]
answer = input("좋아하는 과일은? ")

if answer in fruit:
    print("정답입니다.")
else:
    print("오답입니다.")

#118
warn_investment_list = ["Microsoft", "Google", "Naver", "Kakao", "SAMSUNG", "LG"]
name = input("종목명: ")

if name in warn_investment_list:
    print("투자 경고 종목입니다.")
else:
    print("투자 경고 종목이 아닙니다.")

#119
fruit = {"봄": "딸기", "여름": "토마토", "가을": "사과"}
season = input("제가 좋아하는 계절은: ")

if season in fruit.keys():
    print("정답입니다.")
else:
    print("오답입니다.")

#120
fruit = {"봄": "딸기", "여름": "토마토", "가을": "사과"}
answer = input("좋아하는 과일은? ")

if answer in fruit.values():
    print("정답입니다.")
else:
    print("오답입니다.")

#121
ch = input()

if ch.islower():
    print(ch.upper())
else:
    print(ch.lower())

#122
score = int(input("score: "))

if score >= 81:
    print("grade is A")
elif score >= 61:
    print("grade is B")
elif score >= 41:
    print("grade is C")
elif score >= 21:
    print("grade is D")
else:
    print("grade is E")

#123
rate = {"달러": 1167, "엔": 1.096, "유로": 1268, "위안": 171}
money, currency = input("입력: ").split()
result = float(money) * rate[currency]

print("%.2f 원" % result)

#124
a = int(input("input number1: "))
b = int(input("input number2: "))
c = int(input("input number3: "))

if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)

#125
phone = input("휴대전화 번호 입력: ")
num = phone[:3]

if num == "011":
    company = "SKT"
elif num == "016":
    company = "KT"
elif num == "019":
    company = "LGU"
else:
    company = "알수없음"

print("당신은", company, "사용자입니다.")

#126
code = input("우편번호: ")
code = code[:3]

if code in ["010", "011", "012"]:
    print("강북구")
elif code in ["013", "014", "015"]:
    print("도봉구")
else:
    print("노원구")

#127
num = input("주민등록번호: ")
gender = num.split("-")[1][0]

if gender == "1" or gender == "3":
    print("남자")
elif gender == "2" or gender == "4":
    print("여자")

#128
num = input("주민등록번호: ")
back = num.split("-")[1]
area = int(back[1:3])

if 0 <= area <= 8:
    print("서울입니다.")
else:
    print("서울이 아닙니다.")
