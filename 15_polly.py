class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Drive!!")

class Boat:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Sail!!")

class Plane:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Fly!!")

myCar = Car("KIA","K9")#클래스에 생성자를 기반으로 객체를 생성
#클래스는 객체를 만들기위한 금형이다
myBoat = Boat("Ibiza","Touring 20")
Air = Plane("Boeing","747")

for x in (myCar,myBoat,Air):
    x.move()



'''
oop => dry
Polymorphism 다형성
- 다형성이라는 단어는 "여러형태"를 의미하고 프로그래밍에서는 여러객체나 클래스에서 실행될 수 있는 동일한 이름의 매세드/함수/연산자를 의미함.
'''