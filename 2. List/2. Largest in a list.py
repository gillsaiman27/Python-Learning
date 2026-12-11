# def largest(num):
#     lar = num[0]
#     for number in num:
#         if number > lar:
#            lar = number

#     return lar


# def main():
#     num_list = [2,5,1,6,3]
#     print(f"Largest number in {num_list} is '{largest(num_list)}' ")

# if __name__ == "__main__":
#     main()
    


# def find_largest(lst):
#     largest = 0 
#     for num in lst:
#         if num > largest:
#             largest = num
    
#     return largest

# num = [1, 2, 3, 7, 5, 9]
# print(find_largest(num))

lst = [1, 6, 3, 5, 2, 9]
largest = lst[0]
for i in range(0, len(lst)):
    if lst[i] > largest:
        largest = lst[i]

print(largest)