def bin_to_dec(binary):
    dec = 0
    power = 0
    len = binary.__len__()
    # i = len - 1 
    for i in range(len - 1, -1, -1):
        if binary[i] == '1':
            dec = dec + pow(2, power)
        power += 1
    return dec

def main():
    binary = input("Please enter a binary number: ")
    print(f"Decimal equivalent is: {bin_to_dec(binary)}")

if __name__ == "__main__" :
    main()   
