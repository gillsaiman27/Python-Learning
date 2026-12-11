# def count_even_and_odd(lst):
#     even_count = 0 
#     odd_count = 0

#     even_lst = []
#     odd_lst = []

#     for num in lst:
#         if num % 2 == 0:
#             even_count += 1
#             even_lst.append(num)
#         else:
#             odd_count += 1
#             odd_lst.append(num)
    
#     return even_count, odd_count, even_lst, odd_lst


# lst = [1, 4, 3, 7, 5, 2]
# even, odd, evn_nums, odd_nums = count_even_and_odd(lst)
# print(f"Even elements are {even} which are {evn_nums}\nOdd elements are {odd} which are {odd_nums}")

lst = [4, 7, 1, 8, 9, 2, 3]
evens = 0
odds = 0

i = 0
while i < len(lst):
    if lst[i] % 2 == 0:
         evens += 1
    else:
        odds += 1
    i += 1

# for i in range(0, len(lst)):
#     if lst[i] % 2 == 0:
#         evens += 1
#     else:
#         odds += 1

print(f"Evens counts: {evens}")
print(f"Odd counts  : {odds}")
