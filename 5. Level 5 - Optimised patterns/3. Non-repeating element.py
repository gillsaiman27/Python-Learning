def first_non_repeating_element(lst):
    count = {}

    for num in lst:
        if num in count:
            count[num] += 1 
        else:
            count[num] = 1  

    for num in lst:
        if count[num] == 1:
            return num
    
    return None

nums = [1, 3, 2, 1, 5]  
print(first_non_repeating_element(nums))