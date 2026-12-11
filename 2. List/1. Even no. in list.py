# def count_even_numbers(numbers):
#     count = 0
#     for element in numbers:
#         if element % 2 == 0:
#             count += 1
#     return count


# def main():
#     num_list = [3, 9, 4, 2, 6, 43, 20, 56, 67, 44]
#     result = count_even_numbers(num_list)
#     print(f"\nThere are '{result}' even numbers in the list {num_list}\n")


# if __name__ == "__main__":
#     main()


# def count_even_odd_nums(lst):
#     count_even = 0 
#     count_odd = 0
#     even_lst = []
#     odd_lst = []
#     for num in lst:
#         if num % 2 == 0:
#             count_even += 1
#             even_lst.append(num)
#         else:
#             count_odd += 1
#             odd_lst.append(num)
    
#     return count_even, even_lst, count_odd, odd_lst

# num = [1, 3, 2, 4, 5, 8, 7]
# print(num)
# even_nums, even_lst, count_odd, odd_lst = count_even_odd_nums(num)
# print(f"List with Even numbers: {even_lst}")
# print(f"Even numbers are {even_nums}")
# print(f"Odd numbered list: {odd_lst}")
# print(f"Odd numbers are {count_odd}")
    

def find_even(lst):
    even_lst = []

    i = 0
    while i < len(lst):
        if lst[i] % 2 == 0:
            even_lst.append(lst[i])
        i += 1

    # for i in range(0, len(lst)):
    #     if lst[i] % 2 == 0:
    #         even_lst.append(lst[i])
    
    return even_lst

num = [1, 3, 2, 4, 5, 8, 7]
print(find_even(num))
    

       