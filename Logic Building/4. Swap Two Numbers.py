# def main():
#     a = 5
#     b = 10
#     print("a =", a, "b =", b )

#     temp = a 
#     a = b 
#     b = temp
#     print("a =", a, "b =", b )

# if __name__ == "__main__":
#     main()


""" --- WITHOUT 3RD VARIABLE ---"""

def main():
    a = 5
    b = 10
    print("a =", a, "b =", b)
    
    1. #Tuple unpacking
    # a,b = b,a

    2. #Arithmetic operators
    # a = a + b
    # b = a - b
    # a = a - b

    3. #Bitwise
    a = a ^ b
    b = a ^ b
    a = a ^ b
    print("a =", a, "b =", b)

if __name__ == "__main__":
    main()
