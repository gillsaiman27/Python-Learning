"""--- Count how many pairs of elements have a sum greater than target ---"""

def count_pairs(lst, target):

    pairs = []
    count = 0

    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            pairs.append((lst[i], lst[j]))

            result = lst[i] + lst[j]
            if result > target:
                count += 1

    return pairs, count
    
def main():
    num = [3, 1, 4, 2, 5]
    target = 5
    pairs, count = count_pairs(num, target)

    print(f"\nList of numbers : {num}")
    print(f"The following are all the possible pairs :  \n{pairs}")
    print("--------------------------------------------------")

    if count:
        print(f"Number of Pairs that have sum greater than {target} :  {count}")
    else:
        print("No pair found!")

    print("--------------------------------------------------\n")

if __name__ == "__main__":
    main()

