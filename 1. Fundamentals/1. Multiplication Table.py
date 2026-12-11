""" -----ITERATIVE METHOD----- """

# def print_table(n):
#     for i in range(1,11):
#         print("%d * %d = %d" % (n, i, n*i))

# if __name__ == "__main__":
#     num = int(input("Please Enter a number: "))
#     print_table(num)



""" ----- RECURSION METHOD ----- """

def printTable(n, i=1):
    if i > 10:
        return
    print(n, "*", i, "=", n*i)
    i = i + 1
    printTable(n, i)

def main():
    num = int(input("Please enter your number: "))
    printTable(num)

if __name__ == "__main__":
    main()


