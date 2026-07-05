# Q-1 Write a program which accepts lenght and width of rectangle and prints area.

length = float (input("Enter length of rectangle: "))
width = float (input("Enter width of rectangle: "))

area = length * width
print("Area of rectangle is : ", area)

# Q - 2 Write a program which accepts radius of circle and prints area.
radius = int(input("Enter a number: "))
area = 3.14 *radius * radius
print ("Area of circle is : ", area)

# Q -3 Write a program which one number and checks wheter it is perfect number or not.
num = int(input("Enter a number:  "))
sum_of_divisors = 0

for i in range(1, num):
    if num % i == 0:
        sum_of_divisors += i

if sum_of_divisors == num:
    print(num, "is a perfect number.")
else:
    print(num, "is not a perfect number.")

# Q -4 Write a program which accepts marks and display grade.
marks = 90

if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)