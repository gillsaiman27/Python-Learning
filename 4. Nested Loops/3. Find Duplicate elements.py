def find_duplicate(lst):
    result = []

    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] == lst[j] and lst[i] not in result:
                result.append(lst[i])
    
    return result

def main():
    num = [2, 3, 1, 4, 6, 5]
    result = find_duplicate(num)
    print()
    print(num)
    print("------------------------------------")

    if result:
        print(f"Duplicate elements: {result}")
    else:
        print("No duplicate elements found!")

    print("-------------------------------------\n")

if __name__ == "__main__":
    main()

