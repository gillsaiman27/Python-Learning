units = [
    "Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
    "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eightteen", "Nineteen"
    ]

tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

def dig_To_Word(num):

    if num == 0 :
        return "Zero"
    
    words = ""
    if num >= 100:
        words += units[num // 100] + " Hundered"
        num = num % 100
        if num != 0:
            words += " "

    if num >= 20:
        words += tens[num // 10]
        num = num % 10

        if num != 0:
            words += " " + units[num]
        elif num > 0:
            words += units[num]

        return words
    

def num_To_words(n):
    
    if n == 0:
        return units[0]
    
    thousands = n // 1000
    remainder = n % 1000

    words = " "
    if thousands > 0:
        words += dig_To_Word(thousands) + " Thousand"
        if remainder > 0:
            words += " "
    
    if remainder > 0:
        words += dig_To_Word(remainder)

    return words


# num = int(input("Enter Number: "))
print(dig_To_Word(num=678))
print(dig_To_Word(num=190))
print("--------------------")

n = int(input("Enter Number: "))
# n = int(input("Enter Number"))
# n = int(input("Enter Number"))

print(f"{n}: {num_To_words(n)}")

# print(f"{n}: {num_To_words(n)}")
# print(f"{n}: {num_To_words(n)}")

