num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

if is_prime(num1) and is_prime(num2):
    print("Both numbers are prime.")
    print("Addition =", num1 + num2)
else:
    print("Both numbers are not prime.")