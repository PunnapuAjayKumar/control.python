# 1->  Write a Python program to check whether a given number is positive or negative.

num=int(input("enter the value:"))
if num>=0:
    print("it is positive")
else:
    print("it is negative")


  
# 2-> Write a program to find the greatest number between two numbers.

a=int(input('enter the value:'))
b=int(input('enter the value:'))
if a>b:
    print(a)
else:
    print(b)


# 3-> Write a program to find the greatest number among three given numbers.
a=int(input('enter the value:'))
b=int(input('enter the value:')) 
c=int(input('enter the value:')) 

if a>b>c:
    print(a)
elif b>c>a:
    print(b)
else:
    print(c)


# 4-> Write a program to check whether a given number is divisible by 5 or not.
num=int(input('enter the value:'))
if num%5==0:
    print('it is divisible by 5')
else:
    print('it is not divisible by 5')


# 5-> Write a program to check whether a number is divisible by both 5 and 11.
num=int(input('enter the value:'))
if num%5&11==0:
    print('it is divisible by 5&11')
else:
     print('it is not divisible by 5&11')


# 6-> Write a program to check whether a person is eligible to vote. (Minimum age: 18)
age=int(input('enter the age:'))
if age>=18:
    print('eligible to vote')
else:
    print('not eligible to vote')


# 7-> Write a program to calculate whether a seller gets a profit or loss based on the cost price and selling price.
cost=int(input('enter the cost price:'))
selling=int(input('enter the selling price:'))
if selling>cost:
    print('seller gets the profit')
else:
    print('seller is in loss')


# 8-> Write a program to check whether a number is even or odd using the division operator.
num=int(input('enter the value:'))
if (num/2) .is_integer():
    print('it is even number')
else:
    print('it is odd number')


# 9-> Write a program to check whether a student passed or failed. (Passing marks: 35)
student=int(input('enter the marks:'))
passing_marks=35
if (student>=passing_marks):
    print('student has passed')
else:
    print('student has fail')


# 10-> Write a program to compare two numbers and print whether they are equal, or which one is greater.
a=int(input('enter the value:'))
b=int(input('enter the value:'))
if (a==b):
    print('equal number' )
elif (a>b):
    print('first greatest number' )
else:
    print('second greatest number' )


# 11-> Write a program to check the temperature:
#Above 35: Hot
#Between 20 and 35: Normal
#Below 20: Cold

num=int(input('enter the value:'))

if num>35:
    print('temperature is hot')
elif num>=20:
    print('temperature is normal')
else:
     print('temperature is cold')


# 12-> Write a program to check whether a given year is a leap year or not.
year=int(input('enter the value:'))
if year%4==0:
    print('it is a leaf year')
else:
    print('it is not a leaf year')


# 13-> Write a program to calculate an electricity bill based on units:
#Up to 100 units: ₹2 per unit
#101–200 units: ₹3 per unit
#Above 200 units: ₹5 per unit

units=float(input('enter the value:'))
if units<=100:
    print(units*2,'amount:')
elif units<=200:
     print(units*3,'amount:')
else:
     print(units*5,'amount:' )


# 14-> Write a program to check whether a given number is:
#Between 1 and 50
#Between 51 and 100
#Greater than 100
#Zero or negative

num=int(input('enter the value:'))
if num>1 and num<50:
    print('it is between 1 and 50')
elif num>51 and num<100:
    print('it is between 51 and 100')
elif num>100:
    print('it is greater than 100')
elif num<0:
    print('it is negative')
else:
    print('it is zero ')
