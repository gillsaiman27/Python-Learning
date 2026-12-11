# Initialize result to " "
num = int(input("Enter a number: "))
result = ""

# Start Loop
while num > 0:
    dig = num % 10
    result += str(dig)
    num //= 10

# for i in range(len(str(num))):
#     dig = num % 10
#     result += str(dig)
#     num //= 10

print(result)