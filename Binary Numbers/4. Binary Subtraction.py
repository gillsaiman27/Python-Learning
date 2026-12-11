def sub_bin(bin1, bin2):

    max_len = max(len(bin1), len(bin2))
    bin1 = bin1.zfill(max_len)
    bin2 = bin2.zfill(max_len)

    ones_comp = ""
    for bit in bin2:
        if bit == "0":
            ones_comp += "1"
        else:
            ones_comp += "0"

    two_comp = ""
    carry = 1
    for i in range(max_len - 1, -1, -1):
        total = int(ones_comp[i]) + carry
        two_comp = str(total % 2) + two_comp
        carry = total // 2

    result = ""
    carry = 0
    for i in range(max_len - 1, -1, -1):
        total = int(bin1[i]) + int(two_comp[i]) + carry
        result = str(total % 2) + result
        carry = total // 2

    return result

def main():
    bin1 = input("\n1. Enter first binary number  : ")
    bin2 = input("2. Enter second binary number : ")
    # bin1 = "011110"
    # bin2 = "00101"
    print("---------------------------------------------------")
    print(f"The binary subtraction of '{bin1}' and '{bin2}' is: '{sub_bin(bin1, bin2)}'")
    # print(f"{bin1} - {bin2} = {sub_bin(bin1, bin2)}") # 011001

if __name__ == "__main__":
    main()



