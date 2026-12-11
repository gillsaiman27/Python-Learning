# def possible_pairs(lst):
#     pairs = []

#     for i in range(len(lst)):
#         for j in range(i + 1, len(lst)):
#             pairs.append((lst[i], lst[j]))
    
#     return pairs

# nums = [2, 3, 4, 5]
# print(possible_pairs(nums))


nums = [1, 2, 3, 4, 5]
pairs = []
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        pairs.append((nums[i], nums[j]))
print(pairs)
print(len(pairs))