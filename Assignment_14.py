# Q -1 Write a Lambda function which accepts one number and returns square of that number.
square = lambda No : No * No

def main():
    Ret = square(11)
    print(Ret)

if __name__ == "__main__":
    main()

# Q -2 Write a Lambda function which accepts one number and returns cube of that number.
qub = lambda No : No * No * No

def main():
    Ret1 = qub(7)
    print(Ret1)

if __name__ == "__main__":
    main()

# Q -3 Write a lambda function which accepts two number and returns maximum.
max = lambda No1, No2 : No1 if No1 > No2 else No2

def main():
    Ret3 = max(10,20)
    print(Ret3)

if __name__ == "__main__":
    main()

# Q-4  Write a lambda function which accepts two number and returns minimum number.
min = lambda No1, No2 : No1 if No1 < No2 else No2

def main():
    Ret4 = min(20,10)
    print(Ret4)

if __name__ == "__main__":
    main()

# Q-5 Write a lambda function which accepts one number and returns True if that number is even otherwise returns False.
Evan = lambda No : True if No % 2 == 0 else False

def main ():
    Ret5 = Evan(12)
    print(Ret5)

if __name__ == "__main__":
    main()

# Q -6 Write a lambda function which accepts one number and returns True if that number is odd otherwise returns False.

id = lambda No : True if No % 2 == 0 else False

def main():
    Ret6 = id(17)
    print(Ret6)

if __name__ == "__main__":
    main()

# Q -7 Write a lambda function which accepts one number and returns True if that number is divisible by 5 otherwise returns False.
Test = lambda No : True if No % 5 == 0 else False

def main():
    Ret7 = Test(25)
    print(Ret7)

if __name__ == "__main__":
    main()

# Q-8 Write a lambda function which accepts two number and returns additions.

test2 = lambda No1, No2 : No1 + No2

def main():
    Ret8 = test2(7,9)
    print(Ret8)

if __name__ == "__main__":
    main()

# Q -9 Write a lambda function which accepts two number and returns multiplication.

Test3 = lambda No1, No2 : No1 * No2

def main():
    Ret9 = Test3(9,7)
    print(Ret9)

if __name__ == "__main__":
    main()

# Q-10 Write a lambda function which accepts three numbers and returns lagest number.
#Largest = lambda No1, No2, No3 : No1 if (No1 > No2 and No1 > No3) else (No2 if (No2 > No3) else No3)
Largest = lambda No1, No2, No3 : No1 if (No1 > No2 and No1 > No3) else (No2 if (No2 > No3) else No3)


def main():
    Ret10 = Largest(20,10,40)
    print(Ret10)

if __name__ == "__main__":
    main()