# Q-1 Write a Program which accepts one character and checks whether it is Vowel or Consonant.
ch = input("Enter a character : ")

if len(ch) == 1 and ch.isalpha():
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")

# Q -2 Write a program which accepts one number and prints its factors.
num = 12
for i in range(1, num + 1):
    if num % i == 0:
        print(i)

# Q -3 Write a program which accepts one number and prints subtraction, addition,multiplicaiont and division.
num = 11
print("Subtraction:", num - 5)
print("Addition:", num + 5)
print("Multiplication:", num * 5)
print("Division:", num / 5)

# Q-4 Write a program which accepts one mumber and prints that many numbers in starting from 1.
num = 5
for i in range(1, num + 1):
    print(i)

# Q-5 Write a program which accepts one number and prints that many numbers in revers orders
num = 5
for i in range(num, 0, -1):
    print(i)

