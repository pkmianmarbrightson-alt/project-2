#1.Nested Function 
#2.Function are Nested

'''
def outer():
  x=5
  def inner():
   print(x+5)
  inner()
outer()
'''
'''
def outer(x):
    a=5
    def inner(y):
      b=10
      return a+b+x+y
    return inner

 
Out=outer(50)
print(Out(60))
'''




'''
def payment_successful():
   print("Payment Successfully Completed")

def Pay_Processing(Callback):
   print("Payment Processing") 
   Callback()

Pay_Processing(payment_successful)
'''

#1st queston 
def process(number,callback):
    return callback(number)

def square(x):
    return x * x

result=process(8,square)
print(result)















