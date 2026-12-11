num = int(input("Enter a number: "))
fact_result = 1

if num == 0:
    print(f'Factorial of {num}: {fact_result}')

# for i in range (num, 0, -1 ):
#     fact_result *= i

while num >= 1:
    fact_result *= num
    num -= 1

print(f'Factorial of {num}: {fact_result}')






# 2.
# def fact(num):
#     if num == 0:
#         return 1
    
#     return num * fact(num - 1)

# def main():
#     num = int(input("Enter a number: "))
#     print(fact(num))

# if __name__ == "__main__":
#     main()