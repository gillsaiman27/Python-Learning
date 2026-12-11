def find_pairs(lst, target):
    pairs = []

    for i in range(len(lst)):
        compliment = target - lst[i]
        for j in range(i + 1, len(lst)):
            if lst[j] == compliment:
                pairs.append((lst[i], lst[j]))

    return pairs

def main():
    nums = [1, 5, 2, 7, 3, 6]
    target = 9
    pairs = find_pairs(nums, target)

    print()
    print(nums)
    print("----------------------------------------------------")
    print(f"Target :  {target}")
    
    if pairs:
        print(f"Possible pairs : {pairs}")
    else:
        print("No pair found!")

    print("----------------------------------------------------")    

if __name__ == "__main__":
    main()

    
