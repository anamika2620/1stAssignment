#Name: Anamika Bharti
#Enrollment: 0157AL231027
#Batch: 5
#Batch Time: 10:30 - 12:10

#Basic If–Else Problems:

#1. Write a program to check whether a number is positive, negative, or zero.

num = int(input("Enter a number: "))
if num < 0:
    print("Negative")
elif num > 0:
    print("Positive")
else:
    print("Zero")


#2. Write a program to check whether a number is even or odd.

num = int(input("Enter a non-negative number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")


#3. Write a program to check if a given year is a leap year or not.

year = int(input("Enter a year: "))

if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not Leap Year")


#4. Write a program to find the greatest of two numbers.

num1 = int(input("Enter First number: "))
num2 = int(input("Enter Second number: "))

if num1 > num2:
    print(num1)
else:
    print(num2)


#5. Write a program to check whether a person is eligible to vote (age >= 18).

age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")


#6. Write a program to check whether a given character is a vowel or consonant.

char = input("Enter a Character/ an Alphabet: ")

vow = ['a', 'e', 'i', 'o', 'u']

if char in vow:
    print(char + " is vowel")
else:
    print(char + " is consonant")


#7. Write a program to check if a number is divisible by 5.

num = int(input("Enter a number: "))

if num % 5 == 0:
    print(num, "is divisible by 5")
else:
    print(num, "is not divisible by 5")


#8. Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.

num = input("Enter a number: ")

digit = len(num)

if digit == 1:
    print("Single Digit")
elif digit == 2:
    print("Two Digit")
else:
    print("More than two digits")


#9. Write a program to check whether a student has passed or failed (passing marks = 40).

marks = int(input("Enter your marks: "))

if marks >= 40:
    print("Pass")
else:
    print("Fail")


#10. Write a program to find whether the entered number is a multiple of both 3 and 7.

num = int(input("Enter a number: "))

if num % 3 == 0 and num % 7 == 0:
    print(num, "is a multiple of both 3 and 7")
elif num % 7 == 0:
    print(num, "is a multiple of only 7")
elif num % 3 == 0:
    print(num, "is a multiple of only 3")
else: 
    print(num, "is not a multiple of 3 0r 7")



#Ladder If & Nested If:

#1. Write a program to find the greatest among three numbers.

num1 = int(input("Enter First number: "))
num2 = int(input("Enter Second number: "))
num3 = int(input("Enter Third number: "))

if num1 >= num2 and num1 >= num3:
    print(num1)
elif num2 >= num1 and num2 >= num3:
    print(num2)
else:
    print(num3)


#2. Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).

age = int(input("Enter your age: "))

if age < 13:
    print("Child")
elif age >= 13 and age <= 19:
    print("Teenager")
elif age > 19 and age < 60:
    print("Adult")
else:
    print("Senior")


#3. Write a program to assign grades based on marks:

"""90-100: A,
75-89: B,
50-74: C,
35-49: D,
<35: Fail."""

marks = int(input("Enter the marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
elif marks >= 35:
    print("Grade D")
else:
    print("Fail")

#4. Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides.

side1 = int(input("Enter First side: "))
side2 = int(input("Enter Second side: "))
side3 = int(input("Enter Third side: "))

if side1 == side2 and side2 == side3:
    print("Equilateral")
elif side1 == side2 and side1 != side3:
    print("Isosceles")
elif side1 == side3 and side1 != side2:
    print("Isosceles")
else:
    print("Scalene")


#5. Write a program to check if a character is uppercase, lowercase, digit, or special symbol.

char = input("Enter a Character: ")

if char.islower():
    print("Lower")
elif char.isupper():
    print("Upper")
elif char.isdigit():
    print("Digit")
else:
    print("Symbol")


#6. Write a program to calculate electricity bill based on units:

#Up to 100 units: ₹5 per unit,
#101–200 units: ₹7 per unit,
#Above 200 units: ₹10 per unit.

unit = int(input("Enter your Units: "))

if unit > 200:
    price = (unit-200) * 10 + 1200
elif unit > 100:
    price = (unit-100) * 7 + 500
else:
    price = unit * 5

print("RS.", price)


#7. Write a program to determine the largest of four numbers using nested if.

num1 = int(input("Enter First number: "))
num2 = int(input("Enter Second number: "))
num3 = int(input("Enter Third number: "))
num4 = int(input("Enter Fourth number: "))

if num1 >= num2:
    if num1 >= num3:
        if num1 >= num4:
            maxm = num1
        else:
            maxm = num4
    else:
        if num3 >= num4:
            maxm = num3
        else:
            maxm = num4
else:
    if num2 >= num3:
        if num2 >= num4:
            maxm = num2
        else:
            maxm = num4
    else:
        if num3 >= num4:
            maxm = num3
        else:
            maxm = num4
print(maxm)


#8. Write a program to check if a given year is a century year and also a leap year.

year = int(input("Enter the year: "))

if year%400 == 0:
    print("Leap Year and Century")
else:
    print("Not Leap Year and Century")


#9. Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9), Obese (30+).

BMI = float(input("Enter your weight in kg: "))

if BMI <= 18.5:
    print("Underweight")
elif BMI > 18.5 and BMI <=24.9:
    print("Normal")
elif BMI > 24.9 and BMI <=29.9:
    print("Overweight")
else:
    print("Obese")



#10. Write a program to display the smallest number among three using nested if.

num1 = int(input("Enter First number: "))
num2 = int(input("Enter Second number: "))
num3 = int(input("Enter Third number: "))

if num1 < num2:
    if num1 < num3:
        minn = num1
    else:
        minn = num3
else:
    if num2 < num3:
        minn = num2
    else:
        minn = num3
print(minn)



#For Loop Problems:

#1. Write a program using a for loop to print all Armstrong numbers between 100 and 999. (Armstrong number: sum of cubes of digits equals the number itself. Example: 153 => 1**3+5**3+3**3 = 153).

for i in range(100,1000):
    sum = 0
    num = i
    while num > 0:
        digit = num % 10
        sum += digit**3
        num = num // 10
    if sum == i:
        print(i, end=" ")



#2. Write a program to generate and display the first n prime numbers using a for loop.

n = int(input("Enter value of n: "))
prime = []
num = 2
while len(prime) < n:
    flag = True
    

    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            flag = False
            break
    if flag:
        prime.append(num)

    num += 1
print(prime)



#3. Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits should not exceed 10.

for i in range(1, 500):
    if i % 3 == 0:
        sum = 0
        num = i
        while num > 0:
            ld = num % 10
            sum += ld
            num //= 10
        if sum < 11:
            print(i, end=" ")



#4. Write a program using a for loop to print a pyramid of stars (*) of height n. Example for n=4:

n = int(input("Enter value of n: "))

for i in range(n):
    print(" " * (n-i-1) , end="")
    print("*" * (2*i+1))



#5. Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once) using a for loop.
import string
alphabet = set(string.ascii_lowercase)

s = input("Enter your string: ")
s_low = s.lower()

for char in s_low:
    if char in alphabet:
        alphabet.remove(char)
    if not alphabet:
        break

if not alphabet:
    print("Pangram")
else:
    print("Not Pangram")



#6. Write a program using a for loop to print all twin primes between 1 and 100. (Twin primes: pairs of prime numbers with a difference of 2, e.g., (3,5), (11,13)).

num = 2
prime =[]
for num in range(2,100):
    flag = True
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            flag = False
    
    if flag:
        prime.append(num)
result = []
for i in range(len(prime)-1):
    if prime[i+1] - prime[i] == 2:
        result.append([prime[i], prime[i+1]])

print(result)



#7. Write a program that accepts a number from the user and prints whether it is a Harshad number (number divisible by the sum of its digits) using a for loop.

num = int(input("Enter a number: "))
temp_num = num
sum = 0
while temp_num > 0:
    ld = temp_num % 10
    sum += ld
    temp_num //= 10

if num % sum == 0:
    print("Harshad Number")
else: 
    print("Not Harshad Number")



#8. Write a program to generate Pascal’s Triangle up to n rows using a for loop.

n = int(input("Enter the no. of rows : "))
for i in range(n):
    value = 1
    for j in range(n - i - 1):
        print(" ", end = "")
    for k in range(i + 1):
        print(value, end = " ")
        value = value * (i - k)//(k + 1)
    print()



# 9. To display sum of the series.
n = int(input("Enter n: "))
sum_sq = 0
for i in range(1, n + 1):
    sum_sq += i * i
print("Sum =", sum_sq)




# 10. To check whether the number entered by user is a happy number.
num = int(input("Enter a number: "))
sum_fact = 0
for digit in str(num):
    f = 1
    for i in range(1, int(digit) + 1):
        f *= i
    sum_fact += f
if sum_fact == num:
    print(num, "is a Strong Number")
else:
    print(num, "is not Strong")





#while loop problem
#1 Reverse a number and check if prime

num = int(input("Enter a number: "))
rev = 0
n = num
while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
print("Reverse =", rev)
if rev > 1:
    i = 2
    prime = True
    while i < rev:
        if rev % i == 0:
            prime = False
            break
        i += 1
    if prime:
        print("Prime")
    else:
        print("Not Prime")
else:
    print("Not Prime")




#2 Keep entering numbers until sum of digits > 100
total = 0
while total <= 100:
    num = int(input("Enter a number: "))
    n = num
    while n > 0:
        total += n % 10
        n = n // 10
    print("Current sum of digits =", total)
print("Sum exceeded 100!")




#3 Check Duck number (contains zero but not starting with zero)
num = input("Enter a number: ")
if num[0] == "0":
    print("Not Duck number")
else:
    i = 0
    found = False
    while i < len(num):
        if num[i] == "0":
            found = True
            break
        i += 1
    if found:
        print("Duck number")
    else:
        print("Not Duck number")




#4 Check Happy number
num = int(input("Enter a number: "))
n = num
while n != 1 and n != 4:   # loop until reaches 1 or 4
    sum_sq = 0
    while n > 0:
        digit = n % 10
        sum_sq += digit * digit
        n = n // 10
    n = sum_sq
if n == 1:
    print(num, "is a Happy number")
else:
    print(num, "is Not a Happy number")




#5 Largest Prime Factor
num = int(input("Enter a number: "))
n = num
i = 2
largest = 1
while i <= n:
    if n % i == 0:
        largest = i
        n = n // i
    else:
        i += 1
print("Largest prime factor =", largest)



#6 Accept strings until palindrome entered
while True:
    s = input("Enter a string: ")
    i = 0
    j = len(s) - 1
    pal = True
    while i < j:
        if s[i] != s[j]:
            pal = False
            break
        i += 1
        j -= 1
    if pal:
        print("Palindrome entered! Exiting...")
        break
    else:
        print("Not palindrome, try again.")




#7 Digital root
num = int(input("Enter a number: "))
n = num
while n >= 10:
    sum_d = 0
    while n > 0:
        sum_d += n % 10
        n = n // 10
    n = sum_d
print("Digital root =", n)




#8 Collatz sequence
n = int(input("Enter a number: "))
while n != 1:
    print(n, end=" ")
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
print(1)




#9 Kaprekar number
num = int(input("Enter a number: "))
sq = num * num
s = str(sq)
d = len(str(num))
left = s[:-d]
right = s[-d:]
if left == "":
    left = "0"
if int(left) + int(right) == num:
    print(num, "is a Kaprekar number")
else:
    print(num, "is Not a Kaprekar number")




#10 ATM Simulation
balance = 0
while True:
    print("\nATM Menu:")
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Balance =", balance)
    elif choice == 2:
        amt = int(input("Enter amount to deposit: "))
        balance += amt
        print("Deposited successfully")
    elif choice == 3:
        amt = int(input("Enter amount to withdraw: "))
        if amt <= balance:
            balance -= amt
            print("Withdrawn successfully")
        else:
            print("Insufficient balance")
    elif choice == 4:
        print("Thank you! Exiting...")
        break
    else:
        print("Invalid choice")
