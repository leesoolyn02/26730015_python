



def p20738():
    """Hello를 5번 출력"""
    for i in range(5):
        print("Hello")


def p20739():
    """1부터 입력받은 수까지 출력"""
    n = int(input())
    for i in range(1, n + 1):
        print(i)


def p20740():
    """입력받은 수부터 1까지 역순 출력"""
    n = int(input())
    for i in range(n, 0, -1):
        print(i)


def p20741():
    """1부터 입력받은 수까지 합 출력"""
    n = int(input())
    total = 0
    for i in range(1, n + 1):
        total += i
    print(total)


def p20742():
    """1부터 입력받은 수까지 짝수 출력"""
    n = int(input())
    for i in range(2, n + 1, 2):
        print(i)


def p20743():
    """1부터 n까지 곱하기 """
    n = int(input())
    A = 1
    for i in range(1, n + 1):
        A = A * i
    print(A)


def p20744():
    """1부터 n까지 짝수 출력 """
    n = int(input())
    for i in range(2, n + 1, 2):
        print(i)


def p20745():
    """1부터 n까지 홀수의 합"""
    n = int(input())
    total = 0
    for i in range(1, n + 1, 2):
        total += i
    print(total)


def p20746():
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


def p20747():
    """n을 2로 계속 정수 나눗셈해서 1까지 출력"""
    n = int(input())
    while n >= 1:
        print(n)
        n //= 2


def p20748():
    """0이 들어올 때까지 양의 정수들의 최대값"""
    maximum = 0
    while True:
        n = int(input())
        if n == 0:
            break
        if n > maximum:
            maximum = n
    print(maximum)


def p20749():
    """-1이 들어올 때까지 합계"""
    total = 0
    while True:
        n = int(input())
        if n == -1:
            break
        total += n
    print(total)


def p20750():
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


def p20751():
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


def p20752():
    """문자열을 n번 출력"""
    s = input()
    n = int(input())
    for i in range(n):
        print(s)


def p20753():
    """한 줄로 입력받은 a, b 사이의 정수 합"""
    a, b = map(int, input().split())
    total = 0
    for i in range(a, b + 1):
        total += i
    print(total)


def p20754():
    """1부터 n까지 3의 배수 출력"""
    n = int(input())
    for i in range(3, n + 1, 3):
        print(i)


def p20755():
    """n의 모든 약수 출력"""
    n = int(input())
    for i in range(1, n + 1):
        if n % i == 0:
            print(i)


def p20756():
    """1부터 차례대로 곱한 결과가 n 이상이 되는 최초 곱셈 결과"""
    n = int(input())
    result = 1
    i = 1
    while result < n:
        result *= i
        i += 1
    print(result)


def p20757():
    """0이 입력될 때까지 짝수 개수 세기(종료값 0은 제외)"""
    count = 0
    while True:
        n = int(input())
        if n == 0:
            break
        if n % 2 == 0:
            count += 1
    print(count)


def p20758():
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


PROBLEMS = {
    20738: p20738,
    20739: p20739,
    20740: p20740,
    20741: p20741,
    20742: p20742,
    20743: p20743,
    20744: p20744,
    20745: p20745,
    20746: p20746,
    20747: p20747,
    20748: p20748,
    20749: p20749,
    20750: p20750,
    20751: p20751,
    20752: p20752,
    20753: p20753,
    20754: p20754,
    20755: p20755,
    20756: p20756,
    20757: p20757,
    20758: p20758,
}


if __name__ == "__main__":
    print("반복문1 문제 모음 (#20738~#20758)")
    number = int(input("실행할 문제 번호: "))
    if number in PROBLEMS:
        PROBLEMS[number]()
    else:
        print("해당 문제 번호가 없습니다.")
