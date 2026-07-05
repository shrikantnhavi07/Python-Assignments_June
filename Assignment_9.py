# Q -1
def Display():
    print("Jay Ganesh...")

def main():
    ret1 = Display()
    print(ret1)

if __name__ == "__main__":
    main()
#Q-2
def ChkGreater(No1, No2):
    if No1 > No2:
        return No1
    else:
        return No2
def main():
    Ret2 = ChkGreater(20, 10)
    print(Ret2)


if __name__ == "__main__":
    main()

#Q-3

def sqr(No):
    return No * No

def main():
    Ret3 = sqr(5)
    print(Ret3)

if __name__ == "__main__":
    main()

# Q-4

def cube(No):
    return No * No * No

def main():
    Ret4 = cube(3)
    print(Ret4)

if __name__ == "__main__":
    main()

# Q-5
Num = 15

if Num % 3 == 0 and Num % 5 == 0:
    print(Num)
