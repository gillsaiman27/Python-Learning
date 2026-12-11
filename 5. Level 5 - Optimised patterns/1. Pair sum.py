def find_pairs(lst, target):
    seen = {}
    pairs = []

    for num in lst:
        complement = target - num

        if complement in seen:
            pairs.append((complement, num))

        seen[num] = True

    return pairs

num = [2, 7, 4, 6, 3, 5]
print(find_pairs(num, 12))