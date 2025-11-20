#f1 = ["apple", "banana", "cherry"]
#f2 = ["guava", "mango", "orange"]
#for x in f1:
#    print(x)
#print(f2)


num1 = input("Enter the of Bangla: ")
num2 = input("Enter the of English: ")
num3 = input("Enter the of Math: ")

sum = int(num1) + int(num2) + int(num3)

if sum > 150:
    print("Wrong input.")
elif sum <= 100:
    print("Sorry You are Failed")
else:
    print("Congratulation You are Passed")
    if sum >= 101 and sum < 130:
        print("Your Grade is : B")
    elif sum >= 130 and sum <= 150:
        print("Your Grade is : A")
