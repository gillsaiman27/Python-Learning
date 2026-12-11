def add_binary(bin1, bin2):
    bin_add = ""
    carry = 0
     
    x = len(bin1) - 1      
    y = len(bin2) - 1      

    while x >= 0 or y >= 0:
        sum = int(bin1[x]) + int(bin2[y]) + carry
        x -= 1
        y -= 1

        if sum == 0:
            bin_add = "0" + bin_add
            carry = 0
        elif sum == 1:
            bin_add = "1" + bin_add
            carry = 0
        elif sum == 2:
            bin_add = "0" + bin_add
            carry = 1
        elif sum == 3:
            bin_add = "1" + bin_add
            carry = 1

    if carry == 1:
        bin_add = "1" + bin_add

    return bin_add

def main():
    print("\nEnter first binary number: ") 
    bin1 = input()
    print("Enter second binary number: ")
    bin2 = input()
    print("---------------------------------")
    print(f"The binary sum of '{bin1}' and '{bin2}' is: {add_binary(bin1, bin2)}")

if __name__ == "__main__":
    main()    




