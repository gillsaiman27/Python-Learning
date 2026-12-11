# """--- FIND THE PAIRS OF ELEMENTS WHOSE SUM IS 'TARGET' ---"""
# def find_pairs(lst, target):
#     seen = {}
#     pairs = []

#     for num in lst:
#         complement = target - num

#         if complement in seen:
#             pairs.append((complement, num))

#         seen[num] = True

#     return pairs

# num = [2, 7, 4, 6, 3, 5]
# print(find_pairs(num, 9))


nums = [1, 2, 4, 5, 6, 3]
target = 8
seen = {}
pairs = []

for i in range(len(nums)):
    compliment = target - nums[i]
    if compliment in seen:
        pairs.append((compliment, nums[i]))
    
    seen[nums[i]] = True

print(pairs)
print(seen)

