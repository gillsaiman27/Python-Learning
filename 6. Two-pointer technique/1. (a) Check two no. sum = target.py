"""
--- Return True if at least one pair exists such that their sum equals the target; otherwise return False. ---
        ‣ Strict condition - list must be sorted, otherwise output might be unpredictable. 
"""

def check_sum(lst, target):
    left = 0
    right = len(lst) - 1

    while left < right:
        current_sum = lst[left] + lst[right]

        if current_sum == target:
            return True

        elif current_sum < target:
            left += 1

        else:
            right -= 1
    
    return False

nums = [2, 3, 4, 7, 9]
print(check_sum(nums, 5))