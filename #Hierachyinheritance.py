
#Hierachyinheritance with override Method
'''
class Account:
    def account_type(self):
        print("personal account")

#child class

class SavingsAccount(Account):
    def Salary_type(self):
        print("Pf Account")


class CurrentAccount(Account):
    def Personal_type(self):
        print("This is IDFC account")

    def account_type(self):
        print("This Is A real Account")


#object

S1=SavingsAccount()
C1=CurrentAccount()


S1.account_type()
C1.account_type()
'''










#constructor Method
#1st Question


'''

class person:
    def __init__(self,name,age):
        self.name =name
        self.age =age

class Student(person):
    def __init__(self,name,age,roll_no):
        super().__init__(name,age)
        self.roll_no = roll_no

#object
S=Student("Arjun",22,1121)
print("Name:",S.name)
print("Age:",S.age)
print("Roll_No:",S.roll_no)

'''
                


#2nd Question

'''
class Animal:
    def __init__(self,name,age):
        self.name=name
        self.age=age


class Dog(Animal):
    def __init__(self,name,age,breed):
       super().__init__(name,age)
       self.breed=breed

D1 =Dog("Puppy",1.2,"Male")
print("NAME:",D1.name)
print("AGE:",D1.age)
print("BREED:",D1.breed)
'''











#3rd Question

'''
class Employee:
    def __init__(self,emp_id,):
        self.emp_id=emp_id


class Developer(Employee):
    def __init__(self,emp_id,language,Tester):
       super().__init__(emp_id)
       self.language =language
       self.Tester=Tester
   
#object
D1 =Developer("EMP1121","ENGLISH","Microsoft")
print("EMPLOYEE_ID:",D1.emp_id)
print("LANGUAGE:",D1.language)
print("TESTER:",D1.Tester)

'''
#multiple leve oops 
#4th question


class Father:
    def property(self):
        print("Dad's_House_Proprerty")

class Mom():
    def painting(self):
        print("Wall_clock")

class Son(Father,Mom):
    def Playstation(self):
        print("Ps4")

#object
S=Son()
S.property()
S.painting()
S.Playstation()







