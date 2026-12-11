# def sec_largest(num):
#     lar = num[0]
#     second = num[0]
    
#     for number in num:
#         if number > lar:
#             second = lar
#             lar = number
#         elif number > second and number != lar:
#             second = number

#     return second

# def main():
#     num_list = [2,5,1,6,3]
#     print(f"Second largest number in {num_list} is '{sec_largest(num_list)}' ")

# if __name__ == "__main__":
#     main()  



# Logic to find second largest number (without sorting)
#
# 1. Initialise two variables:
#    - lar (largest)
#    - second (second largest)
#
# 2. Traverse the list one by one:
#    - If current number > lar:
#         → second = lar
#         → lar = current number
#
#    - Else if current number > second AND not equal to lar:
#         → second = current number
#
# 3. Return second
#
# Key Idea:
# We update 'second' in two cases:
#    (1) When a new largest is found
#    (2) When a number lies between largest and second
#
# Time Complexity: O(n) → only one loop    





def second_largest(lst):
    largest = 0 
    second = 0 
    for num in lst:
        if num > largest:
            second = largest
            largest = num
        elif num > second:
            if num != largest:
                second = num
    
    return second

def main():
    num_list = [10, 5, 1, 6, 3]
    print(f"Second largest number in {num_list} is '{second_largest(num_list)}' ")

if __name__ == "__main__":
    main()  
