14주차 강의교안
P16
class Counter:       #클래스 이름 : Counter
def __init__(self):     #생성자
    self.count = 0         #count -> 멤버 변수
def increment(self):    #incremnet() -> 멤버함수 
    self.count += 1


a = Counter()       #Counter() 클래스 -> a라는 실체를 만듦
a.increment()        #a 객체를 이용해서 멤버 함수 increment 호출
a.increment()       #count 값이 증가하여 결과: 카운터의 값 = 2
print("카운터의 값=", a.count)

"""
a = Counter(30)       
a.increment()        
a.increment()  #카운터의 값 = 32
""" 


p17
class Counter:
def __init__(self, initValue=0) :
    self.count = initValue
def increment(self) :
    self.count += 1
a = Counter(0) # 계수기를 0으로 초기화한다. 
b = Counter(100) # 계수기를 100으로 초기화한다.

P19
Lab: TV 클래스

class Television:       #class이름 Television
    def __init__(self, channel, volume, on):        #생성자 (채널, 볼륨, TV상태)
self.channel = channel
self.volume = volume
self.on = on
def show(self):         #멤버함수 show() -> 현재 채널, 볼륨, TV 상태출력
    print(self.channel, self.volume, self.on)
def setChannel(self, channel):      # 멤버함수 setChannel() -> 채널을 전달 받아
    self.channel = channel      #멤버함수 channel 에 저장
def getChannel(self):       #멤버함수 getChannel() -> 멤버변수 channel 가져옴
    return self.channel

t = Television(9, 10, True)     #9 10 True
t.show()
t.setChannel(11)        #11 10 True
t.show()

"""
Tv1= Television(11, 10, True)
s = Tv1 #참조 공유
print(s.channel)    #11
"""

p34,..35...

P36 # 객체를 함수로 정달 할 수 있어야함
# 텔레비전을 클래스로 정의한다. 
class Television:
    def __init__(self, channel, volume, on):
    self.channel = channel
    self.volume = volume
    self.on = on
    def show(self):
        print(self.channel, self.volume, self.on)

# 전달받은 텔레비전의 음량을 줄인다. 
def setSilentMode(t):
    t.volume = 2
# setSilentMode()을 호출하여서 객체의 내용이 변경되는지를 확인한다. 
myTV = Television(11, 10, True);
setSilentMode(myTV)
myTV.show()

p41
# 텔레비전을 클래스로 정의한다. 
class Television:
    serialNumber = 0 # 이것이 클래스 변수이다. 
    def __init__(self, channel, volume, on):
        self.channel = channel
        self.volume = volume
        self.on = on
        Television.serialNumber += 1 # 클래스 변수를 하나 증가한다.
        
# 클래스 변수의 값을 객체의 시리얼 번호로 한다. 
self.number = Television.serialNumber
def show(self):
print(self.channel, self.volume, self.on, self.number)
myTV = Television(11, 10, True);
myTV.show()

p 48 상속 중요함
inheri.py
class Person():    # Person 클래스
    def __init__(self, name):  # 생성자 이름을 초기화 ex) a = Person("han")
        self.name = name

    def getName(self):  # 멤버변수 name을 가져오는 멤버함수(getName())
        return self.name

    def isStudent(self):  # isStudent() 멤버 함수
        return False
    
class Student(Person):  # Student 자식클래스, Person 부모클래스
      # 상속에 특징 -> 자식 클래스가 부모클래스에 모든 멤버를 다 사용
    def __init__(self, name, gpa):
        super().__init__(name)  #super() 부모 클래스에 있는 생성자 호출
        self.gpa = gpa
        
    def isStudent(self): # isStudent() 멤버함수 True 반환 
        return True
    
obj1 = Person("Kim") 
print(obj1.getName(), obj1.isStudent())  #Kim, False

obj2 = Student("Park", 4.3) 
print(obj2.getName(), obj2.isStudent()) # Park , True


파이썬 14주차 강교 p50까지
특수 메소드 제외 (44-47 제외)
클래스 변수, 정보 은닉,상속  꼭 보기

10주차
인덱싱, 슬라이싱
a = "python"
# 마지막 한글자
print(a[-1])

b = "126머 9887"
# 마지막 4글자
print(b[-4::])

# 문자를 거꾸로
print(b[::-1])

# 숫자 와 문자 사이에 + 연산을 쓸수가 없어요
# 문자 + 문자 (O), 숫자 + 문자 (X)
print("hello" + "world")
name = "Kim"
age = 21
print("제 이름은" + name + "입니다. 저는" + str(age) + "살입니다.")

Example 회문 찾기 


# endswith()
a = "test.py"
print(a.endswith("py"))

# split()
a = "1 2 3 4 5"
print(a.split())
a = "1/2/3/4/5"
print(a.split("/"))

# 문자열 -> 문자 분해 리스트 저장
a= "hello world!"
b = list(a)
print(b)

# join()
a = ['apple', 'grape', 'banana']
# 리스트 -> 요소 사이사이에 "-" 넣고 싶다
print("-".join(a))
# 문자열 -> 문자 문자 사이에 "/" 넣고 싶다
b = "python"
print("/".join(b))

#strip()  양쪽 공백(특수단어) 제거 
s = '###$$$this is example$$$###'
print(s.strip("#$"))

# ord() 아스키코드표 문자 -> 10진수 ( A -> 65 , a -> 97)
print(ord('A'))

# chr() 아스키코드표 10진수 -> 문자
print(chr(65))



