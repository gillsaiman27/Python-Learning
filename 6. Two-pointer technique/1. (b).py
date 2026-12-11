""" --- If the question asks for the indices from the original list, 
but your two-pointer logic is running on a sorted copy, 
how would you keep track of where the numbers originally were?
--- """

def check_current_sum_with_indices(lst, target):
    indexed_list = []

    for i in range(len(lst)):
        indexed_list.append((lst[i], i))

    indexed_list.sort()    

    left = 0
    right = len(indexed_list) - 1
    while left < right:
        current_sum = indexed_list[left][0] + indexed_list[right][0]

        if current_sum == target:
            return [indexed_list[left][1], indexed_list[right][1]]
        
        elif current_sum < target:
            left += 1
        
        elif current_sum > target:
            right -= 1

    return None

def main():
    lst = [6, 3, 4, 1, 8, 5]
    target = 2
    result = check_current_sum_with_indices(lst, target)
    
    print("\n-------------------------------------------------------------------------------------")
    if result:
        index1, index2 = result
        print(f"The pair values that sum to the arget is found at indices ('{index1}' and '{index2}').")
    else:
        print("No pair exists that sums to the target!")
    print("-------------------------------------------------------------------------------------\n")

if __name__ == "__main__":
    main()

