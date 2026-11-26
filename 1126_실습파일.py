#파이썬 300제
#1교시 
#56 리스트 + 연산 (리스트 +  리스트) ,중복 허용
lang1 = ["C", "C++", "JAVA"]
lang2 = ["Python", "Go", "C#"]

langs = lang1 + lang2

print(langs) #좌변에 더해진게 먼저 나옴


#57 최대값-> max(), 최소값-> min(), 개수 -> len()
nums = [1, 2, 3, 4, 5, 6, 7]
print("최대값: ", max(nums),"최소값: ", min(nums),"개수: ", len(nums))
#리스트 합 -> sum()
print("리스트 요소의 합: ",sum(nums))
print("리스트 평균: ",sum(nums)//len(nums))


#리스트 중복을 허용 <-> set()
'''다음 두 리스트를 하나만 합친 후, 중복된 요소가 자동적으로 제거되도록
@@@에 들어갈 코드를 작성하시오''' #set
lang1 = [1,2,3,4]
lang2 = [1,2,3]
langs = set(lang1+lang2)
print(langs) # {1,2,3,4} -> 중복된 값은 하나만 표시
print(*langs) #1,2,3,4


#62 리스트 요소 중에 홀수만 출력
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in nums:
    if i % 2 == 1:
        print(i,end="")
 #리스트 안에 축약 형태로 작성(리스트 컴프리헨션)
result=[i for i in nums if i%2 == 1] #짝수면 == 0

#67 join 메서드
interest = ['삼성전자', 'LG전자', 'Naver', 'SK하이닉스', '미래에셋대우']
print(" ".join(interest)) #print(*interest)
#print("/".join(interest)) #삼성전자/LG전자/Naver/SK하이닉스/미래에셋대우

#69 split 메서드 문자열->리스트
string = "삼성전자/LG전자/Naver/ SK하이닉스/ 미래에셋대우"
interest1 = string.split("/")
print(interest1)

#리스트 정렬->리스트이름.sort()(오름차순, 내림차순)
data = [2, 4, 3, 1, 5, 10, 9]
data.sort(reverse=False) #오름차순 sort()
data.sort(reverse=True) #내림차순
print(data)

#내림차순sorted(리스트이름)->sorted(리스트이름,reverse=True)
nums=[5,3,1,4,2]
result = sorted (nums, reverse=True)

#튜플 패스(#71-80)

#별 표현식
 a, b, *c = (0, 1, 2, 3, 4, 5)
 print("a:",a,"b:",b,"c:",c)

#82
 scores = [8.8, 8.9, 8.7, 9.2, 9.3, 9.7, 9.9, 9.5, 7.8, 9.4]
a, b, *valid_score = scores
print(valid_score)

#딕셔너리
a={}
b=set() #집합

#딕셔너리 key:value
#추가 -> dic 이름 ["key"]=value
ice = {"메로나": 1000, "폴라포": 1200, "빵빠레": 1800}
ice["죠스바"] = 1200
ice["월드콘"] = 1500
print(ice)

#key에 해당하는 value를 찾는다
print(ice["key"])

#딕셔너리 요소 삭제
del ice["key"]

# 딕셔너리 인덱싱 -> 메로나 가격 출력
inventory = {"메로나": [300, 20],
             "비비빅": [400, 3],
             "죠스바": [250, 100]}
print("메로나 가격 :", inventory['메로나'][0]) #가격
print("메로나 재고 :", inventory['메로나'][1]) #재고

#딕셔너리 key() -> key들의 집합 
print(inventory.keys()) #리스트로 변환하려면 리스트로 형변환 

#딕셔너리 values()->value들의 집합
print(inventory.vlaues())

#딕셔너리에 다른 딕셔너리를 추가할때 update
icecream = {'탱크보이': 1200, '폴라포': 1200, '빵빠레': 1800, '월드콘': 1500, '메로나': 1000}
new_product = {'팥빙수':2700, '아맛나':1000}
icecream.update(new_product)
print(icecream)


!!!!!!!!!!!!파이썬 300제 101-128 분기문 과제!!!!!!!!!

#반복문 패스

#201 함수 정의 def
def print_coin():
    print("비트코인")


#함수 호출 100번
for _ in range(100):
    print_coin()


# 함수 안에 문자열 100번 출력
def print_coin1():
    print("비트 "*100)
print_coin1()


# 함수에 인수를 전달 -> 함수이름("인수")
def func(a):
    print(a)
func("hello")


# 하나의 문자열을 입력받아 뒤에 :D 이거 붙이시오
def print_smile(string):
    print(string+":D")
print_smile("안녕하세요")


# 세개의 수를 입력받아 가장 큰 값 출력 함수
# 삼항연산자를 사용
def max_val(a,b,c):
    max_v = a
    max_v = b if b > max_v else max_v # 참 if 조건 else 거짓
    max_v = c if c > max_v else max_v
    return max_v


#224
#하나의 딕셔너리를 입력받아 딕셔너리의 key 값을 화면에 출력하는 print_keys 함수를 정의하라
def print_keys(dic):
    for i in dic.keys():
        print(i)

print_keys({"이름":"김말똥", "나이":30, "성별":0})

#226 chunk는 제외

#230
def my_print (a, b) :
    print("왼쪽:", a)
    print("오른쪽:", b)
my_print(b=100, a=200)
>>>
왼쪽: 200
오른쪽: 100


#231 함수 -> 지역 변수 (그안에서만 live)
def n_plus_1(n):
    return n + 1

print(n_plus_1(3))

print(n_plus_1(3))

# 233 문자열을 입력받아 각 문자들로 구성된 리스트로 반환하는 make_list 함수를 정의하라.

def make_list(string):
    return list(string)

print(make_list("abcd"))

#235
def convert_int (string) :
    return int(string.replace(',', ''))

