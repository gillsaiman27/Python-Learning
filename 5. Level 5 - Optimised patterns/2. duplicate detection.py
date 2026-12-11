def find_duplicates(lst):
    count = {}
    repeats = []

    for num in lst:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1

    for num, values in count.items():
        if values > 1:
            repeats.append(num)

    return repeats

nums = [1, 2, 3, 2, 1, 5]
print(find_duplicates(nums))    