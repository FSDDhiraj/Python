# execute a block of code multiple times without rewriting it
#this statements are control flow statements
# a = range(1,21,1)

# for i in a:
#     print(i)
# for i in range(41,0,-1): # stop point is important, start have 0 & Step have 1 as default values
#     print(i)

#5 table
# for i in range(5,51,5):
#     print(i)

# n number table from input
# n = int(input("which table you want : "))
# for i in range(n,(n*10+1),n):
#     print(i)

# Loops on string

# a= 'dhiraj'
# print(len(a))
# for i in range(6):
#     print(i)

#----------break & continue---------
#break - if condition satisfied break whole loop
#continue - if condition satisfied then skip it and move forward with others

# for i in range(1,31):
#     if i == 5:
#         continue
#     elif i == 30:
#         break
#     else:
#         print(i)

#Questions on For Loop
#accept an integer and print hello world n times

# n = int(input("please tell the number: "))
# for i in range(n):
#     print("hello world")

#print natural numbers up to n

# for i in range(1,n+1):
#     print(i)

#factorial of numbers

#print the all factors of a number
#factors of a number are the numbers who are dividing this number and giving reminder 0

# for i in range(1,n+1):
#     if n%i ==0:
#         print(i)

#except a number and check its "perfect number" of not
# a number whose sum  of factors is itself that number
# sum =0
# for i in range(1,n):
#     if n%i == 0:
#         sum += i
# if sum == n:
#     print("Your Number is perfect Number ")
# else:
#     print("Not a perfect Number")

#Check whether the number is prime or not
#This number have just 2 factors 1 & itself
count =0
# for i in range(1,n+1):
#     if n%i == 0:
#         count = count + 1
# if count == 2:
#     print("Prime")
# else:
#     print("Not Prime")
