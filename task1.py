palindrome = ("hello world")
if palindrome == palindrome[::-1]:
    print("Yes")
else:
    print("No")


palindrome = ("level noon")
if palindrome == palindrome[::-1]:
    print("Yes")
else:
    print("No")

words = input().split()

for w in words:
    if w == w[::-1]:
        print(w, end=" ")