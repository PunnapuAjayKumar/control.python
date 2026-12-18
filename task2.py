'''
# 1-> Positive or Negative: Create a list of numbers and use a for loop to check whether each number is positive, negative, or zero.
num=[2,5,6,76,9,0,-2,-6,-8,-5]
for i in range(len(num)):
    if num[i]>0:
        print(num[i],'it is positive')
    elif num[i]<0:
        print(num[i],'it is negative')
    else:
        print(num[i],'it is zero')


# 2-> Even or Odd: Create a list of 10 numbers and print whether each number is even or odd.
num=[2,4,5,7,0,6,10,13,17,19,8]
for i in range(len(num)):
    if num[i]%2==0:
        print(num[i],'it is even')
    else:
        print(num[i],'it is odd')


# 3-> Divisible by 5: Create a list of numbers and print only the numbers divisible by 5.
num=[4,10,15,20,25,29]
for i in range(len(num)):
    if num[i]%5==0:
        print(num[i],'it is divisible by 5')

   
# 4-> Divisible by 3 and 5: Check each number in a list and print whether it is divisible by both 3 and 5.
num=[3,15,19,30,25,45,50]
for i in range(len(num)):
    if num[i]%3&5==0:
        print(num[i],'it is divisible by both 3&5')


# 5-> Greater than 50: Create a list of numbers and check whether each number is greater than 50 or not.
num=[10,30,40,50,70,80,90,100,60,77]
for i in range(len(num)):
    if num[i]>50:
        print(num[i],'it is greater number')
    else:
        print(num[i],'not greater than number')


# 6-> Small or Large: Create a list of numbers and classify each number as small (below 10) or large (10 and above).
num=[10,3,4,5,0,7,12,14,15]
for i in range(len(num)):
    if num[i]>10:
        print(num[i],'it is larger number')
    else:
        print(num[i],'it is smaller number')


# 7-> Square of Numbers: Create a list of numbers and print the square of each number. If the square is greater than 100, print a special message.
num=[2,10,14,3,7,8,9]
for i in range(len(num)):
    if num[i]**2>100:
        print(num[i]**2,'it is greater than 100 and special')
    else:
        print(num[i]**2,'it is a less')


# 8-> Multiple of 10: Create a list and check whether each number is a multiple of 10.
num=[2,5,3,6,9,7,0,15,20,25]
for i in range(len(num)):
    if num[i]%10==0:
        print(num[i],'it is multiple of 10')
    else:
        print(num[i],'it is not multiple of 10')


# 9-> Positive Even or Positive Odd: Check each number and identify whether it is positive even, positive odd, or negative.
num=[2,4,7,8,9,10,11,15,17,-4,-2,-7,0]
for i in range(len(num)):
    if num[i]>0 and num[i]%2==0:
        print(num[i],'it is positive even')
    elif num[i]>0 and num[i]%2!=0:
         print(num[i],'it is positive odd')
    elif num[i]<0:
            print(num[i],'it is negative')
    else:
        print(num[i],'it is zero')

# 10-> Number Range: Create a list and classify each number into these categories:
#1–25
#26–50
#51–100
#Above 100
num=[2,4,26,29,30,49,45,52,59,70,90,100,120,111,130]
for i in range(len(num)):
    if num[i]>1 and num[i]<25:
        print(num[i],'it is less than 25')
    elif num[i]>26 and num[i]<50:
        print(num[i],'it is greater than 25 and less than 50')
    elif num[i]>51 and num[i]<100:
        print(num[i],'it is greater than 51 and less than 100')
    else:
        print(num[i],'it is greater than 100')

#11-> Palindrome: Take a string and reverse it using a for loop. Check whether the original string and reversed string are equal.
user='madam'
rev=''
for i in range(len(user)-1,-1,-1):
    ch=user[i]
    rev=rev+ch
print(rev)

if user==rev:
    print('it is palindrom')
else:
    print('it is not a palindrom')

#12-> Vowels and Consonants: Take a string and check each character to identify vowels and consonants.

user=str(input('enter the name:')) 
ch='a','e','i','o','u'

for i in range(len(user)):

    if user[i] in ch:
        print(user[i],'it is a vowels')
    else:
        print(user[i],'it is a consonants')


#13-> Uppercase or Lowercase: Take a string and check whether each character is uppercase or lowercase.
user=str(input('enter the name:')) 

for i in range(len(user)):
    if user[i] .isupper():
        print(user[i],'it is uppercase')
    elif user[i] .islower():
        print(user[i],'it is lowercase')
    else:
        print('it is not a alphabet')


#14-> Count Digits: Take a string containing letters and numbers. Identify the digits using a for loop.
user=str(input('enter the name:')) 

for i in range(len(user)):
    if user[i] .isalpha():
        print(user[i],'it is a character')
    else:
        print(user[i],'it is a digit')


#15-> Special Characters: Take a string and identify whether each character is an alphabet, digit, or special character.
user=str(input('enter the name:')) 

for i in range(len(user)):
    if user[i] .isalpha():
        print(user[i],'it is a character')
    elif user[i] .isdigit():
        print(user[i],'it is a digit')
    else:
        print(user[i],'it is a special character')


#16-> Character Position: Take a string and print each character along with its index position.
user=str(input('enter the name:')) 
for i in range(len(user)):
        print(user[i],'index position:',i)
'''



#16-> Character Position: Take a string and print each character along with its index position.
user=str(input('enter the name:')) 
for i in range(len(user)):
        print(user[i],'index position:',i)