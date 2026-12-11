def sorting_list(lst):
    temp = 0
    for i in range(len(lst)):
        for j in range(0, len(lst) - i - 1):
            if lst[j] > lst[j + 1]:
                temp = lst[j]
                lst[j] = lst[j + 1]
                lst[j + 1] = temp
    return lst

num = [9, 4, 2, 6, 4, 1, 3]
print("-----------------------------------------------")
print(f"    ‣Original List : {num}")
print(f"    ‣Sorted List   : {sorting_list(num)}")
print("-----------------------------------------------")
    
 
