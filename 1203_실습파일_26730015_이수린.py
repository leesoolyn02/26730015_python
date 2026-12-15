1교시
#14주차 객체지향
#Human  클래스 정의 (클래스 -> 설계도, 객체 -> 설계도를 가지고 실체를 만드는 것) 
class Human:
    pass

#class 생성자(객체를 생성하면 자동 호출되는 함수)
#__init__

class Human:
    def __init__(self):
        print("생성자 호출")

#객체 만들면 -> 생성자 호출 (areum,kim 인스턴스 변수)
areum = Human()
kim = Human()


#제일 먼저 호출???(->초기화)
#Human class (name, age)
class Human:
    def __init__(self,name,age): #self -> class가 가지고 있는 변수를 뜻함 , name & age -> 매게변수
        self.name = name
        self.age = age
areum = Human("아름",25)
print(areum.name,areum.age)
#객체.멤버변수


han = Human("한결", 42)
print(han.name, han.age)

# 클래스 함수 (who)
class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def who(self):
        print("이름 : {} 나이 : {} ".format(self.name, self.age))

areum = Human("아름", 25)
#print(areum.name,areum.age)
areum.who() #객체.멤버함수이름


2교시
#setter(설정) getter(가져오는거)
class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def who(self):
        print('이름 :{} 나이 : {}'.format(self.name, self.age))

    def setInfo(self, na, ag):
        self.name = na
        self.age = ag

han = Human('불명', '미상')
han.who()
han.setInfo('한결', 42)
han.who()

#14주차 슬라이드 16번
class Counter:
    def __init__(self):
        self.counter = 0
    def increment(self):
        self.counter += 1

a = Counter()  #0
a.increment()  #1
a.increment()  #2
a.increment()  #3
print(a.counter)

# 정보 은닉이 없는 경우
class Student:
    def __init__(self):
        self.score = 80

s = Student()
s.score = -100  # 잘못된 점수 입력 가능
print(s.score)

# 정보 은닉을 적용한 경우
class Student:
    def __init__(self):
        self.__score = 80

    #setter (설정)
    def set_score(self, score):
        if 0 <= score <= 100:
            self.__score = score
        else:
            print("잘못된 점수입니다.")

    def get_score(self):
        return self.__score

s = Student()
#s.__score = -100 (xxxxx)
s.set_score(90)
print(s.get_score())

3교시
#객체 참조 -> 주소로 생각 
#클래스 변수 ( p 39 )

# 클래스 변수
class Student:
    school = "한국고등학교"  # 클래스 변수

    def __init__(self, name):
        self.name = name  # 인스턴스 변수 (멤버변수)

print(s1.name)  # 철수
print(s2.name)  # 영희

s1.name = "한결"
print(s1.name)  # 한결
print(s2.name)  # 영희

print(s1.school)
print(s2.school)

Student.school = "숭의여대"
print(s1.school)
print(s2.school)

#print(Student.school)

# 상속

# 부모 클래스
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name}가 밥을 먹습니다.")

    def sleep(self):
        print(f"{self.name}가 잠을 잡니다.")


# 자식 클래스
class Dog(Animal):
    def bark(self):
        print(f"{self.name}가 멍멍 짖습니다.")


# 객체 생성
dog = Dog("바둑이")
cat = Cat("나비")

# 부모 클래스에서 상속받은 메서드
dog.eat()
dog.sleep()

# 자식 클래스만의 메서드
dog.bark()

# 부모 클래스에서 상속받은 메서드
cat.eat()

# 자식 클래스만의 메서드
cat.meow()
