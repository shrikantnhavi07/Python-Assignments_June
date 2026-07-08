# Q-1 Write a programm which contains one function named as Fun().That funcion 
#should display " Hello  from fun " on console.

def fun():
    pass
print("Hello from fun")

# Q-2 Write a program which contains one funcito named as ChkNum() which accept one
# parameter as number. If number is even then it should display 'Even number' otherwise display "Odd numer" 
# on console.
def ChkNum(No):
     if No %2 == 0:
         return "Even Nmber"
     else:
         return "Odd Number" 

def main():
    Ret1 = ChkNum(7)
    print(Ret1)

if __name__ == "__main__":
    main()

# Q-3 Write a program which contains one function named as Add() which accepts 
#two numbers from user and return addtion of that two numbers.

def Add(No1,No2):
    return No1 + No2

def main():
    Ret2 = Add(11,5)
    print(Ret2)

if __name__ == "__main__":
    main()
# Q-4 Write a programm which display 5 times.

for i in range(5):
    print("Marvellouw")

# Q-5 Write a program which display 10 to 1 on screen.

Num = 10

for i in range(Num,0,-1):
    print(i)

# Q-6 Write a program which accepts number from user and check whether that number
# is positive or negative

def Check(No):
    if No == 8:

        return "Positive number"
    elif No == -8:
        return "Negative number"
    elif No == 0:
        return "Zero"
    
def main():
    No3 = Check(0)

    print(No3)

if __name__ == "__main__":
    main()

# Q -7 Write a program which contain one function that accept one number
# that divisiable 5 if divisiable 5 then retun True.

def TrFlse(No):
    if No % 5 == 0:
        return "True"
    else:
        return "False"
    
def main():
    Ret4 = TrFlse(25)

    print(Ret4)

if __name__ == "__main__":
    main()

# Q -8 Write a program which accept number form user and print that number of '*' on screen.
# please suggest python program

num = int(input("Enter a number"))
 
for i in range(num):
    print("*")

# Q-9 Write a program which display first 10 even number on screen. 

def FEven():
    sum = 0
    num = 2
    while sum < 10:
        print(num)
        num +=2
        sum += 1

FEven()

# Q -10 write a program which accept name name from user and display length of its name.

def name_len ():
    name = input("Enter your name: ")
    print(" Lenght of name is : ", len(name))

name_len()