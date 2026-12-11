def count_unique_elements(lst):
    data = {}

    for num in lst:
        if num in data:
            data[num] += 1
        else:
            data[num] = 1

    return len(data)

nums = [1, 2, 3, 2, 1, 5]
print(count_unique_elements(nums))