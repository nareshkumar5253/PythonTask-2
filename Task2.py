#Bitwise Operator Tasks 

#1 Create two variables a = 10 and b = 6.Print the result of a & b.

a = 10
b = 6

print(a & b)

#2Create two variables x = 12 and y = 5.Print the result of x | y.

x = 12
y = 5

print(x | y)

#3.Create a variable num = 8.Print the result of ~num.

num = 8
print(~num)

#4.Create two variables a = 15 and b = 9.Print the result of a ^ b.

a = 15
b = 9

print(a ^ b)

#5.Create a variable num = 7.Perform left shift by 2 and print the result.

num = 7
print(num << 2)

#6.Create a variable num = 20.Perform right shift by 1 and print the result.
num = 20
print(num >> 1)

#7.Take two numbers from user input and print AND result.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a & b)

#8.Take two numbers from user input and print XOR result.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a ^ b)



#String Tasks 

#9.Create a string "hi" and print it 4 times using replication.

name = "hi"
print(name * 4)

#10.Create a string "python" and print it 3 times.

name = "python"
print(name * 3)


#11.Create two strings "super" and "man" and combine them using + operator.

a = "super"
b = "man"
print(a + b)

#12.Create three strings "hello", " ", "world" and print "hello world".
a = "hello"
b = " "
c = "world"

print(a + b + c)

#13.Take a name from user input and print it 5 times.

name = input("Enter your name: ")
print(name * 5)


# 14.Take two strings from user input and concatenate them.

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

print(str1 + " "+ str2)



# Input & Type Casting Tasks 

#15.Take a name from user input and print its data type.

name = input("Enter your name: ")
print(type(name))

#16. Take age from user input and convert it into integer.

age = int(input("Enter your age: "))
print(age)

#17.Take two numbers from user input and print their sum.

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print(num1 + num2)

#18.Take two marks from user input and print their average.

mark1 = int(input("Enter first mark: "))
mark2 = int(input("Enter second mark: "))

average = (mark1 + mark2) / 2
print(average)

#19.Take two numbers from user input and print 3*a*2 + b - 2.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

result = 3 * a * 2 + b - 2
print(result)

#20. Take a number from user input and print its data type before and after type casting.

num = input("Enter a number: ")
print("Before type casting:", type(num))

num = int(num)
print("After type casting:", type(num))



#Unit Digit Tasks 

#21.Take a number as string input and print the last digit.

num = input("Enter a number: ")
print(num[-1])

#22. Take a number and print the unit digit using % operator.

num = int(input("Enter a number: "))
print(num % 10)

#23. Take a number and remove the last digit using // operator.

num = int(input("Enter a number: "))
print(num // 10)

#24.Take a number and print the second last digit.
num = int(input("Enter a number: "))
print((num // 10) % 10)

#25.Take a 5 digit number and print its last digit.
num = int(input("Enter a 5 digit number: "))
print(num % 10)

#If Statement Tasks 

#26. Create a program that checks if 10 ≥ 5 and prints a message.

if 10 >= 5:
    print("10 is greater than or equal to 5")


#27.Take a number from user input and check if it is greater than 50.

num = int(input("Enter a number: "))

if num > 50:
    print("The number is greater than 50")

#28.Take age from user input and check if age ≥ 18.

age = int(input("Enter your age: "))

if age >= 18:
    print("Age is greater than or equal to 18")


#29.Take a number and check if it is greater than 100.

num = int(input("Enter a number: "))

if num > 100:
    print("Number is greater than 100")


#30.Take a number and check if number ≥ 0.
num = int(input("Enter a number: "))

if num >= 0:
    print("Number is greater than or equal to 0")


#If-Else Tasks 

#31.Take a number and check if it is even or odd.
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

#32.Take marks from user input and check if pass or fail (pass ≥ 35).

marks = int(input("Enter your marks: "))

if marks >= 35:
    print("Pass")
else:
    print("Fail")


#33.Take a number and check if it is positive or negative
num = int(input("Enter a number: "))

if num >= 0:
    print("Positive number")
else:
    print("Negative number")

#34.Take a number and check if it is greater than 10 or not.
num = int(input("Enter a number: "))

if num > 10:
    print("Number is greater than 10")
else:
    print("Number is not greater than 10")

#Nested If Tasks 

#35.Create a program for job eligibility:
    #Conditions
    #Age ≥ 18
    #Height ≥ 160
    #Weight ≥ 60
    #Print selected or rejected.

age = int(input("Enter age: "))
height = int(input("Enter height: "))
weight = int(input("Enter weight: "))

if age >= 18:
    if height >= 160:
        if weight >= 60:
            print("Selected")
        else:
            print("Rejected")
    else:
        print("Rejected")
else:
    print("Rejected")

#36.Create a college admission program:
    #Conditions
    #Marks ≥ 60
    #Age ≥ 17

marks = int(input("Enter marks: "))
age = int(input("Enter age: "))

if marks >= 60:
    if age >= 17:
        print("Admission Granted")
    else:
        print("Admission Rejected")
else:
    print("Admission Rejected")


#37.Create a sports selection program:
    #Conditions
      #Age ≥ 16
      #Height ≥ 150
    #Weight ≥ 50

age = int(input("Enter age: "))
height = int(input("Enter height: "))
weight = int(input("Enter weight: "))

if age >= 16:
    if height >= 150:
        if weight >= 50:
            print("Selected")
        else:
            print("Rejected")
    else:
        print("Rejected")
else:
    print("Rejected")



#Match Statement Tasks 

#38.Take a number (1-7) and print day name using match.
num = int(input("Enter a number (1-7): "))

match num:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid input")

#39.Take a number (1-3) and print:
     #1 → Red
     #2 → Blue
    #3 → Green
 
num = int(input("Enter a number (1-3): "))

match num:
    case 1:
        print("Red")
    case 2:
        print("Blue")
    case 3:
        print("Green")
    case _:
        print("Invalid number")
    

# 40.Take a number (1-4) and print:
    #1 → Apple
    #2 → Mango
    #3 → Orange
    #4 → Banana

num = int(input("Enter a number (1-4): "))

if num == 1:
    print("Apple")
elif num == 2:
    print("Mango")
elif num == 3:
    print("Orange")
elif num == 4:
    print("Banana")
else:
    print("Invalid number")