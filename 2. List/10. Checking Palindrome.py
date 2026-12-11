def is_palindrome(lst):
    rev = []
    n = len(lst)

    for i in range(n-1, -1, -1):
        rev.append(lst[i])

    if rev == lst:
        print("Palindrome!")
    else:
        print("Not Palindrome!")

# num = [1, 4, 3, 5, 7]
num = [1, 2, 3, 2, 1]
is_palindrome(num)
