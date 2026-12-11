# """--- SHIFT ALL ZEROES TO THE END OF A LIST WHILE MAINTAINING THE EXACT ORDER OF NON-ZEROES ---"""
# def move_zeroes_to_end(lst):
#     pos = 0 
#     for num in lst:
#         if num != 0:
#             lst[pos] = num
#             pos += 1 
    
#     for i in range(pos, len(lst)):
#         lst[i] = 0
    
#     return lst

# num = [2, 0, 4, 0, 3, 5]
# print(move_zeroes_to_end(num))

# lst = [1, 4, 0, 2, 5, 0, 3]
# pos = 0
# for num in lst:
#     if num != 0:
#         lst[pos] = num
#         pos += 1

# for i in range(pos, len(lst)):
#         lst[i] = 0    

# print(lst)

nums = [2, 6, 0, 3, 7, 0, 5, 1, 0]
pos = 0
for i in range(len(nums)):
    if nums[i] != 0:
        nums[pos] = nums[i]
        pos += 1
for x in range(pos, len(nums)):
    nums[x] = 0

print(pos)
print(nums)
