# Q-1  Write a lambda function using map() which accepts accepts a list of numbers and returns a list of squares of each number
Squ = lambda No : (No % 2 == 0)

Squ1 = lambda No :(No * No)


def main():
    Var = [13,21,22,34,7,9]

    print("Input is data is :", Var)

    FVar = list(filter(Squ,Var))
    print("Data after filter:", FVar)

    Mvar = list(map(Squ1,FVar))
    print("Data after map:", Mvar)


if __name__ == "__main__":
    main()

#Q-2 Write a lambda function using filter() which accepts a list of number and returns a list of evean numbers


Test = lambda No : (No % 2 == 0)

def main():
    Data = [11, 12, 13, 14, 15,16]
    print("Input data is Data :", Data)

    Fdata = list(filter(Test,Data))
    print("Data is Evan data", Fdata)

if __name__ == "__main__":
    main()

# Q-3 Write a lambda function using filter() which accepts a list of number and returns a list of odd numbers


Test1 = lambda No : (No % 2 != 0)


def main():
    Data1 = [21, 22, 23, 24, 45, 46, 37]
    print("Data is :" , Data1)
    FData = list(filter(Test1,Data1))
    print("Data is odd:", FData)

if __name__ == "__main__":
    main()

# Q-4 Write a lambda function using reduce() which accepts a list of number and returns addition of all numbers.

from functools import reduce

Test2 = lambda No1, No2 : (No1 + No2)

def main():
    Data2 = [10,20,30,40,50,60]
    print(" This is list data :", Data2)

    RData = reduce(Test2,Data2)
    print ("Data after rudece:", RData)

if __name__ == "__main__":
    main()

# Q - 5 Write a lambda function using reduce() which accepts a list of number and returns max number.

Test3 = lambda No1 , No2 : No1 if No1 > No2 else No2

def main():
    Data3 = [21, 55, 7, 24, 45, 46, 37]
    print(Data3)
    Rdata = reduce(Test3,Data3)
    print("Max data:", Rdata)

if __name__ == "__main__":
    main()

# Q-6 Write a lambda function using reduce() which accepts a list of number and returns minimum number.

from functools import reduce

Test4 = lambda No1, No2: No1 if No1 < No2 else No2

def main():
    Data4 = [21, 55, 7, 24, 45, 46, 37]

    print("Print data :", Data4)

    RData = reduce(Test4,Data4)

    print("Reduced min value:", RData)

if __name__ == "__main__":
    main()

# Q-7 Write a lambda function using filter() which accepts a list of strings and returns a list of strings having
# length greater than 5.

Test5 = lambda Str : len(Str) > 5

def main():
    Data5 = ["Python", "SAS", "C++", "Pandas", "MachineLearning", "SQL"]
    print("Input data is:", Data5)

    FData = list(filter(Test5, Data5))
    print("Strings with length greater than 5:", FData)


if __name__ == "__main__":
    main()

# Q-8 Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

Test6 = lambda No: No % 3 == 0 and No % 5 == 0

def main():
    Data6 = [15, 10, 9, 25, 30, 55, 33,18]
    FData = filter(Test6,Data6)
    print("Filter data of divisiable :", FData)

if __name__ == "__main__":
    main()

#Scripting 
Data6 = [15, 10, 9, 25, 30, 55, 33, 18]
FData = list(filter(lambda No: No % 3 == 0 and No % 5 == 0, Data6))
print(FData)

# Q-9 Write a lambda function using reduce() which accepts a list of number and 
# returns the product of all elements.

from functools import reduce
Test7 = lambda No1, No2 : No1 * No2

def main():
    Data7 = [2,3,4,7,9]

    RData = reduce(Test7,Data7)

    print("Product of all elements :", RData)

if __name__ == "__main__":
    main()

# Q-10 Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

Test8 = lambda No: No % 2 == 0

def main():
    Data8 = [11, 12, 13, 14, 15, 16]
    FData = list(filter(Test8, Data8))
    print("Filterd even number:" ,FData)
    print("count of even number:", len(FData))

if __name__ == "__main__":
    main() 
