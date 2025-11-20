def c(num1, num2):

    sum = num1 * num2
    print("Output : ",sum)
    return sum

def check(num1, num2):
    sum = num1 + num2
    print("Calculate value should be : ",sum)
    return sum

num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))

if c(num1, num2) == check(num1 , num2):
    print("perfect")

else:
    print("wrong")