""" --- TWO LISTS BEING ANAGRAM MEANS SAME ELEMENTS AND SAME FREQUENCY --- """

def is_anagram(l1, l2):
    if len(l1) != len(l2):
        return False
    
    count = {}
    i = 0
    while i < len(l1):
        if l1[i] in count:
            count[l1[i]] += 1
        else:
            count[l1[i]] = 1
        i += 1

    for x in range(len(l2)):
        if l2[x] not in count:
            return False
        else:
            count[l2[x]] -= 1
            if count[l2[x]] < 0:
                return False

    for freq in count.values():
        if freq != 0:
            return False
        
    return True


def main():
    num1 = [5, 4, 3, 2, 1]
    num2 = [3, 2, 1, 4, 5]

    result = is_anagram(num1, num2)
    
    print("\n  ----- ANAGRAM CHECK -----")
    print(f"First List  : {num1}")
    print(f"Second List : {num2}")
    print("-----------------------------------")

    if result:
        print("Result      : Anagram ✓")
    else:
        print("Result      : Not Anagram ✗")

    print("------------------------------------")

if __name__ == "__main__":
    main()





    
        


