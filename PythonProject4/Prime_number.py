prime_list = []
start = 0
num = int(input("Enter a number: "))  

for i in range(start, num + 1):
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        if i > 1:
            prime_list.append(i)

print(prime_list)
print(len(prime_list))
