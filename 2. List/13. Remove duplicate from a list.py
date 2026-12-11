def remove_duplicate(lst):
    unique_lst = []

    for num in lst:
        if num not in unique_lst:
            unique_lst.append(num)

    return unique_lst

num = [1, 2, 1, 4, 1]
print(remove_duplicate(num))      