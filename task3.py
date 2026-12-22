#1-> Write a Python program to find the highest number in a list using two for loops.

num=[20,40,5,69,3,92,84,94,100,4,9]
n=len(num)
max=num[0]
for i in range(n):
    for j in range(n-1):
        if num[j]>max:
            max=num[j]
print(max)


#2-> Write a Python program to find the smallest number in a list using two for loops.
num=[20,40,5,69,3,92,84,94,100,4,9]
n=len(num)
min=num[0]
for i in range(n):
    for j in range(n-1):
        if num[j]<min:
            min=num[j]
print(min)


#3-> Write a Python program to find all even numbers in a list using nested for loops.
num=[2,4,3,5,8,9,3,7,11,17]
n=len(num)
even=0
odd=0
for i in range(n):
    for j in range(1):
        if num[i]%2==0:

            even+=1
            print(num[i],'it is a even')
        else:
            odd+=1
            print(num[i],'it is a odd')
print('total even number:', even)
print('total even number:', odd)


#4-> Write a Python program to find all odd numbers in a list using nested for loops.
num=[2,3,4,5,7,9,8,11,13,15]
n=len(num)
even=0
odd=0
for i in range(n):
    for j in range(1):
        if num[i]%2!=0:
            odd+=1
            print(num[i],'it is a odd')
        else:
            even+=1
            print(num[i],'it is a even')
            
print('total odd number',odd)
print('total even number',even)


#5-> Write a Python program to count how many even numbers are present in a list.
num=[2,3,4,5,5,6,7,3,56,65,84]
count=0
odd=0
for i in range(len(num)):
    for j in range(1):
        if num[i]%2==0:
            count+=1
            print(num[i],'it is a even')
        else:
            odd+=1
            print(num[i],'it is a odd')
    
    
print('it is a count of even',count)
print('it is a count of odd',odd)


#6-> Write a Python program to count how many odd numbers are present in a list.
num=[2,3,4,5,5,6,7,3,56,65,84]
n=len(num)
count=0
even=0
for i in range(n):
    for j in range(1):
        if num[i]%2!=0:
            count+=1
            print(num[i],'it is a odd')
        else:
            even+=1
            print(num[i],'it is a even')

print('count of odd',count)
print('count of even',even)


#7-> Write a Python program to find all numbers greater than 10 in a list.
num=[2,4,5,8,63,8,85,7,10,21,45,0]
n=len(num)
greatest=0
small=0
for i in range(n):
    for j in range(1):
        if num[i]>10:
            greatest+=1
            print(num[i],'it is a greatest number')
        else:
            small+=1
            print(num[i],'it not a greatest number')

print('total greatest number:',greatest)
print('total not a greatest number:',small)


#8-> Write a Python program to find all numbers less than 20 in a list.
num=[20,24,53,9,4,5,2,5,6,7,12,15,18,19,30]
count=0
great=0
for i in range(len(num)):
    for j in range(1):
        if num[i]<20:
            count+=1
            print(num[i],'it is a smallest')
        else:
            great+=1
            print(num[i],'it is not a smallest')

print('total number less than 20:',count)
print('total number notless than 20:',great)


#9-> Write a Python program to count positive and negative numbers in a list.
num=[3,4,2,23,29,-3,-32,-33,30,-31,53,1,0,-2,-11]
n=len(num)
positive=0
negative=0
for i in range(n):
    for j in range(1):
        if num[i]>=0:
            positive+=1
            print(num[i],'it is a positive')
        else:
            negative+=1
            print(num[i],'it is a negative')

print('total positive number:',positive) 
print('total negative number:',negative) 


#10-> Write a Python program to find all numbers divisible by 5 in a list.
num=[2,4,5,8,63,8,85,7,10,21,45,0]
n=len(num)
count=0
small=0
for i in range(n):
    for j in range(1):
        if num[i]%5==0:
            count+=1
            print(num[i],'it is a divisible by 5')
        else:
            small+=1
            print(num[i],'it is not divisible by 5')

print('total numbers divisible by 5:',count)      
print('total numbers not divisible by 5:',small)      


#11-> Write a Python program to find the sum of all elements in a list using nested loops.
num=[2,4,5,8,63,8,85,7,10,21,45,0]
n=len(num)
total=0
for i in range(n):
    for j in range(1):
            total=num[i]+total
            
            print('adding:',num[i],'total:',total)

print('sum of all elements:',total)


#12-> Write a Python program to count how many numbers are greater than 50 in a list.
num=[2,4,5,8,63,8,85,7,10,21,45,0,51,59,90]
n=len(num)
count=0
for i in range(n):
    for j in range(1):
        if num[i]>50:
            count+=1
            print(num[i],'greater than 50')

print('count of greater than 50:',count)


#13-> Write a Python program to find numbers divisible by both 2 and 5.
num=[2,4,5,8,63,8,85,7,10,21,45,0,51,59,90]
n=len(num)
count=0
for i in range(n):
    for j in range(1):
        if num[i]%2==0 and num[i]%5==0:
            count+=1
            print(num[i],'it is divisible by both 2&5')
        else:
            print(num[i],'it is not divisible by both 2&5')

print('it is divisible by both 2&5:',count)


#14-> Write a Python program to find numbers divisible by 3 but not divisible by 2.
num=[3,6,30,21,8,92,48,27,33,99,47,82,84]
n=len(num)
count=0
for i in range(n):
    for j in range(1):
        if num[i]%3==0 and num[i]%2!=0:
            count+=1
            print(num[i],'it is divisible by 3 not by 2')
        else:
            print(num[i],'it is divisible by both 3and2')

print('number of elements divisible by 3 not by 2:',count)


#15-> Write a Python program to count how many numbers are less than 100 in a list.
num=[20,489,74,942,22,90,100,102,504,30,290]
n=len(num)
count=0
for i in range(n):
    for j in range(1):
        if num[i]<100:
            count+=1
            print(num[i],'it is a less than 100')
        else:
            print(num[i],'it is greater than 100')

print('number of elements less than 100:',count)


#17-> Write a Python program to check whether a given number is present in a list.
num=[20,489,74,942,22,90,100,102,504,30,290]
n=len(num)
num1=22
for i in range(n):
    for j in range(1):
        if num[i]==num1:
            print(num[i],'it is present in list')


#18-> Write a Python program to count how many times a given number appears in a list.
num=[3,4,5,2,4,3,2,89,77,11,83,4,5,1,14]
n=len(num)
num1=4
count=0
for i in range(n):
    for j in range(1):
        if num[i]==num1:
            count+=1
            print(num[i],'it is given number')
        else:
            print(num[i],'it is not a given number')

print('given number is repeated in a list:',count)


#19-> Write a Python program to find duplicate numbers in a list.
num=[3,4,5,2,4,3,2,89,77,11,83,4,5,1]
n=len(num)
count=0
for i in range(n):
    for j in range(i+1,n):
        if num[i]==num[j]:
            if num[i] not in num[:i]:
                print(num[i],'is aduplicate number')
                count +=1
            break   
print('total duplicate number:',count)


#20-> Write a Python program to find numbers that appear only once in a list.
num=[3,4,5,2,4,3,2,89,77,11,83,4,5,1]
n=len(num)
total=0
for i in range(n):
    count=0
    for j in range(n):
        if num[i]==num[j]:
            count+=1
    if count==1:
        print(num[i],'it appears only ones')
        total+=1
    

print('it is appear only one in list:',total)

#21-> Write a Python program to compare each element with every other element in a list and print equal numbers.
num=[4,6,2,4,6,8,9,18,9,23]
n=len(num)
search=0
for i in range(n):
    for j in range(i+1,n):
        if num[i]==num[j]:
            search+=1
            print(num[i],'it is a equal')

print(search,'it is the equal number')


#22-> Write a Python program to find pairs of numbers whose sum is 10.
num=[4,6,2,4,6,8,9,18,9,23]
n=len(num)
sum=0
for i in range(n):
    for j in range(i+1,n):
            if num[i]+num[j]==10:
                  sum+=1
                  print(num[i], '+', num[j],'=10')
print('total pair of sum 10:', sum)


#23-> Write a Python program to find pairs of numbers whose difference is 5.
num=[4,6,2,4,6,8,9,18,9,23]
#num=[1,6,2,7]

n=len(num)
count=0

for i in range(n):
    for j in range(i+1,n):
        if abs(num[i] - num[j]) == 5:
            count += 1
            print(num[i], '-', num[j],'=5')

print('total pairs difference 5:', count)


#24-> Write a Python program to find pairs of numbers where the first number is greater than the second number.
num=[4,6,2,4,6,8,9,18,9,23]
n=len(num)
count=0

for i in range(n):
    for j in range(i+1,n):
        if num[i]>num[j]:
           
                print(num[i],'>',num[j])
                count+=1
                

print('first is greatest of second:',count)


#25-> Write a Python program to count how many pairs have an equal value.
num=[4,6,2,4,6,8,9,18,9,23]
n=len(num)
count=0

for i in range(n):
    for j in range(i+1,n):
        if num[i]==num[j]:
            print(num[i],'=',num[j])
            count+=1
print('it is a equal value:',count)


#26-> Write a Python program to find pairs of even numbers in a list.
num=[4,6,2,4,6,8,9,18,9,23]
n=len(num)
count=0
for i in range(n):
    for j in range(i+1,n):
        if num[i]%2==0 and num[j]%2==0:
            #if num[i]==num[j]:
                print(num[i],',',num[j])
                count+=1
print('it is a even pair:',count)


#27-> Write a Python program to find pairs of odd numbers in a list.
num=[4,6,2,4,6,8,9,18,9,23]
n=len(num)
count=0
for i in range(n):
    for j in range(i+1,n):
        if num[i]%2!=0 and num[j]%2!=0:
            print(num[i], ',' ,num[j])
            count+=1
print('total pair of odd number:',count)


#28-> Write a Python program to find pairs where both numbers are divisible by 3.
num=[2,4,3,9,6,12,15,84,99,38,92,48]
n=len(num)
count=0

for i in range(n):
    for j in range(i+1,n):
        if num[i]%3==0 and num[j]%3==0:
            print(num[i], ',', num[j])
            count+=1
print('total pair divisible by 3', count)


#29-> Write a Python program to check whether a list contains duplicate elements.
num=[4,6,2,4,6,8,9,18,9,23]
n=len(num)
count=0

for i in range(n):
    for j in range(i+1,n):
        if num[i]==num[j]:
            if num[i] not in num[:i]:
                print(num[i],'it is aduplicate')
                count+=1
print('total number is a duplicate:',count)


#30-> Write a Python program to find all pairs of numbers whose product is 20.
num=[4,6,2,4,6,8,9,18,9,23,4,5]
n=len(num)
count=0

for i in range(n):
    for j in range(i+1,n):
        if num[i] * num[j]==20:
            print(num[i], ',', num[j])
            count+=1
print('total pair of number whose product 20:',count)
