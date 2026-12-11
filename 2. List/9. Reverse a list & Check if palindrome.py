# def is_palindrome(lst):
#     rev = []
#     n = len(lst)

#     for i in range(n-1, -1, -1):
#         rev.append(lst[i])

#     if rev == lst:
#         print("\nPalindrome!\n")
#     else:
#         print("\nNot Palindrome!\n")

# num1 = [1, 4, 3, 5, 7]
# num2 = [1, 2, 3, 2, 1]
# is_palindrome(num1)


# def reverse_list(lst):
#     rev_lst = []

#     for i in range(len(lst) - 1, -1, -1):
#         rev_lst.append(lst[i])

#     return rev_lst

# num_list = [1, 4, 3, 7, 5]
# print(reverse_list(num_list))

lst = [3, 6, 2, 6, 3]
rev = []

for i in range(len(lst) - 1, -1, -1):
    rev.append(lst[i])

print(f"Original List: {lst}")
print(f"Reversed List: {rev}")
print(rev == lst)