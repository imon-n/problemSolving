num1 = 0
num2 = 1

num = int(input("enter number : "))

for i in range(num):
    newNum = num1 + num2
    print(newNum)
    num2 = num1
    num1 = newNum

