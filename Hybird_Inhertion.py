#1 Question
'''''
class A:
    def ShowA():
        print("This Is A Class")
#function inhertis
class B(A):
    def ShowB():
        print("This Is B Class")
    
class C(A):
    def ShowC():
        print("This IS C Class")

class D(B,C):
    def ShowD():
        print("This Is B & C Class")
Dark =D
Dark.ShowA()
Dark.ShowB()
Dark.ShowC()
Dark.ShowD()
'''
''''
#2nd Question 
class person:
    def name (self):
        print("SURIYA")

class Student(person):
    def roll(self):
        print("2427")

class Employee(person):
    def emp_id(self):
        print("Sur2427")
 
class WorkingStudent(Student,Employee):
    def Work(self):
        print("HTC Global Service")
    
#object
S1=Student()
S1.name()
E1=Employee()
E1.name()
WS=WorkingStudent()
WS.emp_id()
WS.Work()

'''



'''
#3rd Question
class Device:
    def power_on(self):
        print("ZEBSTER_PC!")
class Phone(Device):
    def call(self):
        print("9884986356")


class Laptop(Device):
    def code(self):
        print("F11234")


class SmartDevice(Phone,Laptop):
    def Iphone(self):
        print("Apple20_Pro")
#Object
D1=Device()
D1.power_on()


P1=Phone()
P1.call()


L1=Laptop()
L1.code()


SD=SmartDevice()
SD.Iphone()
'''

'''

#4th Question

class Camera:
    def take_photo(self):
        print("Smile_Pleace")


class MusicPlayer():
    def play_music(self):
        print("Aleaxaaa")


class SmartPhone(Camera,MusicPlayer):
    def Samsung(self):
        print("Galaxy")


#object
SP=SmartPhone()
SP.take_photo()
SP.play_music()
SP.Samsung()

'''



class Dog():
    def Sound(self):
        print(["Dog make's sound"])

class Cat(Dog):
    def Sound(self):
        print(["Cat catch fish"])


D1=Dog()

C1=Cat()



D1.Sound()
C1.Sound()


