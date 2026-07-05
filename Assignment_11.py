
# Q -1 write a program which accept one number print count of digits in that numb
num = int(input("Enter a number: "))

if num <= 1:
    print ("not prime")
else:
    for i in range(2, num):
        if num % i == 0:
            print("not prime")
            break
        else:
            print("prime")


num = int (input("Enter a number: "))

# Q-2 - write a progam which accepts one number and print sum of digits. input would 123 and output 6
num = int(input("Enter a number: "))
count = 0

while num > 0:
    num = num // 10
    count += 1

print("Count of digits is:", count)

# Q -3 write a progam which accepts one number and print sum of digits.

num = int(input("Enter a number: "))
sum_digits = 0

while num > 0:
    sum_digits += num % 10
    num //= 10

print("Sum of digits is:", sum_digits)

# Q -4 Write a program which accept one number and prints revers of that number.

num = 123
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

print("Reversed number is:", reverse)

#Q-5 Write a program which accept one number and checks whether it is palindrom or not.

num = int(input("Enter a number: "))
original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

if reverse == original:
    print("Palindrome")
else:
    print("Not a Palindrome")