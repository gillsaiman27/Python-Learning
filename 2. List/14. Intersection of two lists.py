def intersection(lst1, lst2):
    count = {}
    result = []
    
    for num in lst1:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1
    
    for num in lst2:
        if num in count and count[num] > 0:
            result.append(num)
            count[num] -= 1
    
    return result

num1 = [1, 3, 5, 2, 1, 7]
num2 = [3, 6, 9, 2, 1, 1]
print(intersection(num1, num2))