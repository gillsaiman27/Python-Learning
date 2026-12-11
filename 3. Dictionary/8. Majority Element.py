"""
 MAJORITY ELEMENT IS WHEN ITS OCCURENCE IS MORE THAN THE LENGTH OF THE LIST // 2
 i.e. if frequency is greater than len(lst) // 2
"""

def find_majority_element(lst):
    count = {}
    i = 0
    while i < len(lst):
        if lst[i] in count:
            count[lst[i]] += 1
        else:
            count[lst[i]] = 1

        i += 1

    for num, freq in count.items():
        if freq > len(lst) // 2:
            return num
        
def main():
    nums = [3, 2, 1, 2, 4, 2, 2]
    print(f"\n{nums}")
    element = find_majority_element(nums)
    print('------------------------------------')
    if element:
        print(f"Majority element: {element}")
    else:
        print("No majority element found.")
    print('------------------------------------')

if __name__ == "__main__":
    main()