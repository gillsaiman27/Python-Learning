# num = [49,12,3,5,6]
# smallest = num[0]

# for nums in num:
#     if nums < smallest:
#         smallest = nums
        
# print(smallest)

def find_smallest(lst):
    smallest = lst[0]

    for num in lst:
        if num < smallest:
            smallest = num
    
    return smallest
