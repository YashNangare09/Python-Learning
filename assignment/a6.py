ch = input("Enter a character: ")

a = ord(ch)

print("ASCII value:", a)
print("Previous character:", chr(a-1))
print("Next character:", chr(a+1))