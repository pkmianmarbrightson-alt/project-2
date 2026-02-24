#1st queston 
'''
def process(number,callback):
    return callback(number)

def square(x):
    return x * x

result=process(8,square)
print(result)
'''


'''
#2nd question
 

def  greet_user(idfc,callback):
     callback(idfc)


def to_appercase(idfc):
     print (idfc.upper())
    

greet_user("Bank",to_appercase)

'''


'''

def factorial(n):
    if n==1:
     return(1)
  
    return n* factorial(n-1)
print (factorial(5))

def print_numbers(n):
    if n <= 0:
        return
    print_numbers(n - 1)  # Recursive call
    print(n)              # Print after recursion

# Example
print_numbers(5)
