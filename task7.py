n = [1, 2, 3, 4]

even = 0
odd = 0

for num in n:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers:", even)
print("Odd numbers:", odd)