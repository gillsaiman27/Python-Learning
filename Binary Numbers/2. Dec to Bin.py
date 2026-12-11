def dec_to_bin(dec):
    if dec == 0:
        return "0"
    binary = ""
    while dec > 0:
        binary = str(dec % 2) + binary
        dec //= 2
    return binary
 

def main():
    decimal_number = int(input("\nEnter a decimal number: "))
    binary_representation = dec_to_bin(decimal_number)
    print(f"The binary representation of '{decimal_number}' is '{binary_representation}'\n")


if __name__ == "__main__":
    main()
