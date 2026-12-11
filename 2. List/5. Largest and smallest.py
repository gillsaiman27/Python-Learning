nums = [10, 3, 13, 6, 1, 89]
if not nums:
    raise ValueError('List cannot be empty')

largest = nums[0]
sec = float('-inf')
smallest = float('inf')

# Loop through the remaining elemenst
for n in nums:
    # if current element is greater than largest, then update largest and second largest
    if n > largest:
        sec = largest
        largest = n

    # in case of current element is not largest but greater than the current value assigned to second largest   
    elif n > sec and n != largest:
        sec = n

    # if current element smaller than the current value of smallest
    if n < smallest:
        smallest = n

print(f"Largest: {largest}")
print(f"Second Largest: {sec}")
print(f"Smallest: {smallest}")