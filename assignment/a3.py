n = int(input("Enter a number: "))

temp = n
rev = 0

while temp > 0:
    r = temp%10
    rev = rev*10+r
    temp = temp//10

if n == rev:
    print("Palindrome number")
else:
    print("Not palindrome number")