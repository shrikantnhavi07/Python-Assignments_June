#Q-1
Count = 4
while Count <= 40:
    print(Count)
    Count = Count + 4
    
# Q -2

n = int(input("Enter a number: "))
sum_num = 0

for i in range(1, n + 1):
    sum_num = sum_num + i

print("Sum of first", n, "natural numbers is:", sum_num)


# Q-3

def fact():
    Num = 5 * 4 * 3 * 2 * 1
    return Num

print("Factorial of 5 is:", fact())

# Q-4
n = int(input("Enter a number: "))

for i in range(2, n + 1, 2):
    print(i)


#Q -5
n = int(input("Enter a number: "))

for i in range(1, n + 1, 2):
    print(i)