


# ───────────────── 연습문제 1 ─────────────────
 연습문제_1():
    """Hello를 5번 출력"""
    for i in range(5):
        print("Hello")


# ───────────────── 연습문제 2 ─────────────────
 연습문제_2():
    """기존 합본에 있는 풀이 보존. 문제 원문 검증 필요."""
    """1부터 입력받은 수까지 짝수 출력"""
    n = int(input())
    for i in range(2, n + 1, 2):
        print(i)


# ───────────────── 연습문제 3 ─────────────────
연습문제_3():
    """1부터 입력받은 수까지 합 출력"""
    n = int(input())
    total = 0
    for i in range(1, n + 1):
        total += i
    print(total)


# ───────────────── 연습문제 4 ─────────────────
 연습문제_4():
    """1부터 n까지 짝수 출력 """
    n = int(input())
    for i in range(2, n + 1, 2):
        print(i)


# ───────────────── 연습문제 5 ─────────────────
연습문제_5():
    """1부터 차례대로 곱하다가 n 이상이 될 때 마지막에 곱한 수"""
    n = int(input())
    result = 1
    i = 1
    while True:
        result *= i
        if result >= n:
            print(i)
            break
        i += 1


# ───────────────── 연습문제 6 ─────────────────
 연습문제_6():
    """0이 들어올 때까지 양의 정수들의 최대값"""
    maximum = 0
    while True:
        n = int(input())
        if n == 0:
            break
        if n > maximum:
            maximum = n
    print(maximum)


# ───────────────── 연습문제 7 ─────────────────
def 연습문제_7():
    """1 ADD, 2 DELETE, 3 SEARCH, 4 PRINT, 5 EXIT, 기타 ERROR"""
    while True:
        n = int(input())
        if n == 1:
            print("ADD")
        elif n == 2:
            print("DELETE")
        elif n == 3:
            print("SEARCH")
        elif n == 4:
            print("PRINT")
        elif n == 5:
            print("EXIT")
            break
        else:
            print("ERROR")


# ───────────────── 자가진단 1 ─────────────────
def 자가진단_1():
    """1부터 입력받은 수까지 출력"""
    n = int(input())
    for i in range(1, n + 1):
        print(i)


# ───────────────── 자가진단 2 ─────────────────
def 자가진단_2():
    """입력받은 수부터 1까지 역순 출력"""
    n = int(input())
    for i in range(n, 0, -1):
        print(i)


# ───────────────── 자가진단 3 ─────────────────
def 자가진단_3():
    """1부터 n까지 곱하기 """
    n = int(input())
    A = 1
    for i in range(1, n + 1):
        A = A * i
    print(A)


# ───────────────── 자가진단 4 ─────────────────
def 자가진단_4():
    """1부터 n까지 홀수의 합"""
    n = int(input())
    total = 0
    for i in range(1, n + 1, 2):
        total += i
    print(total)


# ───────────────── 자가진단 5 ─────────────────
def 자가진단_5():
    """n을 2로 계속 정수 나눗셈해서 1까지 출력"""
    n = int(input())
    while n >= 1:
        print(n)
        n //= 2


# ───────────────── 자가진단 6 ─────────────────
def 자가진단_6():
    """-1이 들어올 때까지 합계"""
    total = 0
    while True:
        n = int(input())
        if n == -1:
            break
        total += n
    print(total)


# ───────────────── 자가진단 7 ─────────────────
def 자가진단_7():
    """1 NEW, 2 OPEN, 3 SAVE, 4 QUIT, 기타 AGAIN"""
    while True:
        n = int(input())
        if n == 1:
            print("NEW")
        elif n == 2:
            print("OPEN")
        elif n == 3:
            print("SAVE")
        elif n == 4:
            print("QUIT")
         break
        else:
            print("AGAIN")


# ───────────────── 형성평가 1 ─────────────────
def 형성평가_1():
    """문자열을 n번 출력"""
    s = input()
    n = int(input())
    for i in range(n):
        print(s)


# ───────────────── 형성평가 2 ─────────────────
def 형성평가_2():
    """한 줄로 입력받은 a, b 사이의 정수 합"""
    a, b = map(int, input().split())
    total = 0
    for i in range(a, b + 1):
        total += i
    print(total)


# ───────────────── 형성평가 3 ─────────────────
def 형성평가_3():
    """1부터 n까지 3의 배수 출력"""
    n = int(input())
    for i in range(3, n + 1, 3):
        print(i)


# ───────────────── 형성평가 4 ─────────────────
def 형성평가_4():
    """n의 모든 약수 출력"""
    n = int(input())
    for i in range(1, n + 1):
        if n % i == 0:
            print(i)


# ───────────────── 형성평가 5 ─────────────────
def 형성평가_5():
    """1부터 차례대로 곱한 결과가 n 이상이 되는 최초 곱셈 결과"""
    n = int(input())
    result = 1
    i = 1
    while result < n:
        result *= i
        i += 1
    print(result)


# ───────────────── 형성평가 6 ─────────────────
def 형성평가_6():
    """0이 입력될 때까지 짝수 개수 세기(종료값 0은 제외)"""
    count = 0
    while True:
        n = int(input())
        if n == 0:
            break
        if n % 2 == 0:
            count += 1
    print(count)


# ───────────────── 형성평가 7 ─────────────────
def 형성평가_7():
    """A ADD, B BACK, C COPY, D DELETE, E EXIT, 기타 NONE"""
    while True:
        ch = input()
        if ch == "A":
            print("ADD")
        elif ch == "B":
            print("BACK")
        elif ch == "C":
            print("COPY")
        elif ch == "D":
            print("DELETE")
        elif ch == "E":
            print("EXIT")
            break
        else:
            print("NONE")
