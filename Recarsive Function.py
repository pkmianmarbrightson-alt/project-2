#!st Question
'''

def factorial(n):
    if n==1:
     return(1)
  
    return n* factorial(n-1)
print (factorial(5))
'''
# Countdown Recursive function

#2nd question 
'''
def countdown(n):
    if n==0:
      print(n)
    else:

     print (n)
     countdown(n-1)
print(countdown(5)) 
'''

#1nd question

'''
def recarsive(n):
    if n<=0:
       return
    recarsive(n -1)
    print(n) 


recarsive(5)
'''

#3nd question

'''
def natural(n):
    if n<=1:
      return(n)
    else:
       return n+natural(n-1)
print (natural(5))

'''

'''
# 4th Question

def Factorial_function(n):
    if n==1 or n == 0:
        return 1
    return n*Factorial_function(n-1)

print(Factorial_function(6))


'''

'''
#5th Question

def power(x,n):
    if n ==0:
        return 1
    return x * power(x, n-1)
print(power(2,5))

'''



'''

def Count_digits(n):
   n =abs(n)
   if n <10:
       return 1
   return 1 + Count_digits(n//10)
print(Count_digits(12345))

'''
''''
i=0
for i in range (5):
    i+=1
    print(i)
'''
class dog:
  def __init__(self,name,age):
    self.name=name
    self.age=age

  def bark(self):
   print(self.name+"very Sarp dog")
   print(str(self.age) +"Months")

My_simba=dog("SIMBA:",3)
My_simba.bark()

