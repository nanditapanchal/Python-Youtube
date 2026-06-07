print("Namaste, welcome to Python Journey")
# single line comment
"""Multi
 line
 comment"""

# Variable

Name = "Nandita"
print (Name)

#Naming Conventions

SheriyanSchool  = "Students" # Pascal Case
sheriyanSchool  = "Students" # camel Case
sheriyan_school  = "Students" # snake_case

# Data Types

# 1.Integer

a = 12
print(type(a))

# 2.Float

a=3.4 
print(type(a))
b=12/4
print(type(b))

# 3. Complex
a=2j # only j is used as imaginary part
print(type(a))

# 4. String
'hchcih' # under quotes always treated as string

# 5. Boolean
a = True

# Unicode in Strings

a = "A"
print(ord(a)) 

a=65
print(chr(a))

# String Indexing

a="Python"
print(a[0]) 
print(a[-6])

# String Slicing

a="Nandita Panchal"
print(a[0:7:1])

# Type Conversion

a=12
print(type(a)) # before conversion ->integer

a=str(a)
print(type(a)) # after conversion ->string

print(a)

# Type Conversion Types

# Implicit -> done by python itself 
a=12
print(a/2) # 6.0 -> float

# Explicit -> done by user
a=12
print(float(a)) # 12.0 -> float

# a= int(input("Enter a number: "))
# print(a)

# name = input("Enter your name: ")
# age= int(input("Enter your age: "))

# print("Hello", name, "you are", age, "years old.")

# print(126>130)
# print((456==456)!= (235==236))
# print(12 < 10 or 45 == 56 or 69 > 70 or 15 != 13)
# print(True and bool(0))

# a=int(input("Enter a number: "))
# if a>10:
#     print("The number is greater than 10")
# if a<10:
#     print("The number is less than 10")
# else:
#     print("The number is equal to 10")
# a= int(input("Enter a number: "))
# b= int(input("Enter another number: "))
# if a>b:
#     print(a)
# else:
#     print(b)    

# gender =input("Enter your gender (M/F):")

# if gender == "M" or gender == "m":
#     print("Good Morning Sir")
# elif gender == "F" or gender == "f":
#     print("Good Morning Ma'am")

# else:
#     print("Good Morning User")

# num = int(input("Enter a number: "))
# if(num % 2==0):
#     print(f"{num} is an even number")
# else:
#     print(f"{num} is an odd number")

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))

# if age>=18:
#     print(f"Hello {name}, you are a valid voter")
# else:
#     print(f" Hello {name}, you are not a valid voter")

# year = int(input("Enter a year: "))
# if year %100 == 0 and year %400 == 0:
#     print(f"{year} is a leap year")
# elif year %100 != 0 and year %4 == 0:
#     print(f"{year} is a leap year")
# else:
#     print(f"{year} is not a leap year")

# temp = int(input("Enter the temperature: "))
# if temp < 0:
#     print("Freezing Cold")
# elif temp >=0 and temp < 10:
#     print("Very Cold")
# elif temp >=10 and temp <20:
#     print("Cold")
# elif temp >= 20 and temp<40:
#     print("Hot")
# elif temp >= 40:
#     print("Very Hot")


# Loops

# for i in range(1,11):
#     print(5*i)

# a=int(input("Enter a number: "))
# for i in range(1,11):
#     print(a*i)

# a="SHERIYANS"
# for i in range(0,9):
#     print(a[i])

# for i in range(len(a)):
#     print(a[i])

# for i in range(1,21):
#     if i ==15:
#         continue
#     print(i)
# i=int(input("Enter a number: "))
# for i in range(1,21):
#     if i== 50:
#         print("Break is executed")
#         break 
#     print (i)
# else:
#     print("Breakis not executed")


# a=int(input("Enter a number: "))
# for i in range(a):
#     print("Hello World")

# num =int(input("Enter a number: "))
# for i in range(1,num+1):
#     print(i)

# a=int(input("Enter a number: "))
# for i in range(a,0,-1):
#     print(i)

# a=int(input("Enter a number: "))
# for i in range(1,11):
#     print(f"{a} * {1} = ", a*i)

# n=int(input("Enter a number: "))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
# print(sum)

# n=int(input("Enter a number: "))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i

# print(f"Your factorial is {fact}")


# n=int(input("Enter a number: "))
# even=0
# odd =0
# for i in range(1,n+1):
#     if i%2 == 0:
#         even = even +i
#     else:
#         odd = odd +i
# print(f"Sum of even numbers is {even}")
# print(f"Sum of odd numbers is {odd}")   


# n=int(input("Enter a number: "))

# for i in range(1,n+1):
#     if n%i == 0:
#         print(i)

# n=int(input("Enter a number: "))
# sum =0
# for i in range(1,n):
#     if n%i == 0:
#         sum = sum+ i
# if sum == n:
#     print(f"{n} is a perfect number")
# else:
#     print(f"{n} is not a perfect number")

# n = int(input("Enter a number:" ))
# count =0
# for i in range(1,n+1):
#     if n%i == 0:
#         count = count + 1

# Prime Number
# if count == 2:
#     print(f"{n} is a prime number")
# else:   print(f"{n} is not a prime number")


# Reverse the string

# a="SHERIYANS"
# for i in range(len(a)-1,-1,-1):
#     print(a[i])


# Palimdrome

# a = input("Enter a string: ")
# b = ""  empty string is used to store the reverse of the string a
# for i in range(len(a)-1,-1,-1): len(a) -1 is used to get the last index of the string and -1 is used to decrement the index by 1 in each iteration of the loop
#     b = b + a[i] a[i] is used to get the character at index i of the string a and b is used to store the reverse of the string a by concatenating the characters at index i of the string a in each iteration of the loop
# if a == b:
#     print(f"{a} is a palindrome")
# else:   print(f"{a} is not a palindrome")

# a= "fuiewgf2e88^%$#$%^&*()"

# char =0
# dig =0
# spch =0

# for i in a:
#     if i.isalpha():
#         char+=1
#     elif i.isdigit():
#         dig+=1
#     else:        spch+=1
# print(f"Number of characters is {char}\n Number of digits is {dig}\n Number pf special character is {spch}")


# a = int(input("Enter a number: "))

# while a>0:
#         # """use of modulus operator to get the last digit of the number"""
#     print(a%10)
#     #// """use of floor division to remove the last digit of the number"""
#     a = a//10

# a = int(input("Enter a number: "))
# rev = 0
# while a>0:
#     rev = rev*10 + a%10
#     a = a//10
    
# print(rev)

# a = int(input("Enter a number: "))
# # copy is used because the value of a will be changed in the while loop and we need the original value of a to compare with rev to check if the number is palindrome or not
# copy = a 
# rev = 0
# while a>0:
#     rev = rev*10 + a%10
#     a = a//10
# if copy == rev:
#     print(f"{copy} is a palindrome")
# else:
#     print(f"{copy} is not a palindrome")

# import random 
# num = random.randint(1,11)
# tries = 0
# while True:
#     guess = int(input("Guess a number between 1 and 10: "))

#     if guess == num:
#         tries+=1
#         print("Congratulations! You guessed the number correctly.")
#         break

#     elif num< guess:
#         tries+=1
#         print("Too high! Try again.")
#     elif num > guess:
#         tries+=1
#         print("Too low! Try again.")
#     else:    print(f"Sorry, you guessed the number wrong. The correct number was {num}.")

# def sum():
#     a = int(input("Enter a number: "))
#     b = int(input("Enter another number: "))
#     print(f"The sum of {a} and the {b} id {a+b}")
# sum()

# def sum(a,b):
#     print(f"The sum of {a} and {b} is {a+b}")
# sum(b=5, a=10)

# # Palindrom of a String

# def palindrome(str):
#     str = input("Enter a string: ")
#     rev = ""
#     for i in range(len(str)-1, -1, -1):
#         rev = rev + str[i]
#     if rev == str:
#         print(f"{str} is a palindrome")
#     else:
#         print(f"{str} is not a palindrome")
# palindrome(str)

# return is used to return a value from a function and it also terminates the function. It is used when we want to get a value from a function and use it in another part of the program.


# list = ["aaple", "banana"]
# print(list)


# a = [1,23,4,5,66,67]
# print(a[5:0:-1])
# for i in a:
#     print(i) # in this we can access the value of the list but not the index of the list
# for i in range(len(a)):
#     print(a[i])  # in this we can access the index and value of the list 


# # append method -> used to add an element at the end of the list

# list = [1,2,3,4,5]
# list.append(6)
# print(list)

# # insert method -> used to add an element at a specific index of the list
# list.insert(0,0)
# print(list)

# # remove method -> used to remove an element from the list

# list.remove(0)
# print(list)

# # extend method -> used to add multiple elements at the end of the list

# list.extend([7,8,9])
# print(list)

# # print positive and negative numbers from a list

# l = [-45,67, 12, -68, 90, 23, -56]
# # for i in l:
# #     if i>=0:
# #         print(f"{i} is a positive number")
# #     else:
# #         print(f"{i} is a negative number")
# print("Positive numbers are: ")
# for i in l:
#     if i>=0:
#         print(i)
#     print
# print("Negative numbers are: ")
# for i in l:
#     if i<0:
#         print(i)

# # Mean of a List

# l = [912,56,83, 67,45]
# sum = 0
# for i in l:
#     sum = sum + i # sum+i adds the value of i to the sum variable in each iteration of the loop and updates the value of sum with the new value. This way we can get the total sum of all the elements in the list after the loop is executed.
#     mean = sum/len(l)
# print(f"The mean of the list is {mean}")

# greatest number in a list

# l = [912,56,83, 67,45]

# greatest = l[0] # we assume that the first element of the list is the greatest number and then we compare it with the other elements of the list to find the greatest number
# index = 0 
# # for i in l:
# #     if i>greatest:
# #         greatest = i
# # print(f"The greatest number in the list is {greatest} and its index is {l.index(greatest)}") # l.index(greatest) is used to get the index of the greatest number in the list
# for i in range(len(l)):
#     if l[i]>greatest:
#         greatest = l[i]
#         index = i
# print(f"The greatest number in the list is {greatest} at index {index}")

# # Second Largest

# l = [1,56,83, 67,45]
# largest = l[0]
# sec_largest = l[0]
# for i in l:
#     if i>largest:
#         sec_largest = largest
#         largest = i
#     elif i > sec_largest:
#         sec_largest = i
# print(f"The Largest number in the list is {largest}")
# print(f"The second largest number in the list is {sec_largest}")
# 
# # Check if a list is sorted or not
# l= [1,2,3,4,5]
# for i in range(len(l)-1):
#     if l[i]<l[i+1]:
#         continue
#     else:
#         print("The list is not sorted")
# else:
#     print("The list is sorted")

##SET
# a1 = {1,2,3,4}
# for i in a1:
#     print(i)
# a = {1,2,3,4}
# b= {3,4,5,6}
# print(a.difference(b))
# print(a-b)


 