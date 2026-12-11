def find_duplicate_elements(lst):
    count = {}
    i = 0
    while i < len(lst):
        if lst[i] in count:
            count[lst[i]] += 1
        else:
            count[lst[i]] = 1
        i += 1

    duplicates = []
    for num, freq in count.items():
        if freq != 1:
            duplicates.append(num)
    
    return duplicates

def main():
    nums = [7, 9, 7, 3, 6, 5, 5]
    print()
    print(nums)
    print('----------------------------------------------')
    print(f"Duplicates Elements : {find_duplicate_elements(nums)}")
    print('----------------------------------------------\n')

if __name__ == "__main__":
    main()
