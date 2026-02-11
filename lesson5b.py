# functions with parameters---------:_values passed inside function definations in parenthesis.

# arguments------------:_at the calling point of functions.


def greet(name):
    print("Hi",name)
    print("Good morning",name)
    print("Good bye",name,"Lets meet tomorrow.....")

greet("Joe")


def add(num1,num2):
    sum= num1+num2
    print("The sum is",sum)


add(20,30)
add(70,40)
add(10,20)


def subtract(num1,num2):
    sum=num1-num2
    print("The subtraction value is:",sum)

subtract(20,30)


def divide(num1,num2):
    sum=num1/num2
    print("The division is:",sum)
divide(100,50)


def multiply(num1,num2):
    sum=num1*num2
    print("The product is:",sum)

multiply(30,2)


def modulus(num1,num2):
    sum=num1%num2
    print("The modulus is:",sum)

modulus(100,20)

def simple(principal,rate,time):
    sum=principal*rate*time/100
    print("The simple interest is:",sum)
simple(20000,20,2)


def area(base,height):
    sum=base*height/2
    print("The area of triangle is:",sum)

area(30,20)


def floordivision(num1,num2):
    sum=num1//num2
    print("The floor division is:",sum)

floordivision(20,30)

def square(side):
    sum=side*4
    print("The area of the squareis:",sum)
square(10)


def bodymassindex(weight,height):
    sum=weight/(height*height)
    print("The bodymassindex is:",sum)

bodymassindex(300,20)