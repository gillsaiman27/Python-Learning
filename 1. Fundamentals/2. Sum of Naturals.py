# """ --- ITERATIVE --- """

# # def findSum(n):9
# #     sum = 0 
# #     i = 1

# #     while i <= n:
# #         sum = sum + i
# #         i = i + 1
# #     return sum

# # if __name__ == "__main__":
# #     num = int(input("Please enter a number: "))
# #     print(findSum(num))


# """ --- RECURSION --- """

# def findSum(n):
#     if n == 1:
#         return 1
#     return n + findSum(n - 1)

# def main():
#     num = int(input("Please enter a number: "))
#     print(findSum(num))
    
# if __name__ == "__main__":
#     main()
    

# vowels_lst = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
# name = "GILL"
# count = 0 

# for i in range(len(name)):
#     if name[i] in vowels_lst:
#         count +=1 

# print(count)  


# def reverse_string(s):
#     rev_str = ""

#     # for i in range(len(s) - 1, -1, -1):
#     #     rev_str = rev_str + s[i]


#     i = len(s) - 1
#     while i >= 0:
#         rev_str += s[i]
#         i -= 1
    
#     return rev_str

# print(reverse_string("GILL"))


# def check_prime(num):
#     if num <= 1:
#         return False
    
#     # i = 2
#     # while i < num:
#     #     if num % i == 0:
#     #         return False
#     #     i += 1

#     # --- Efficient way ---
#     # --- Reduces Time By Minimizing Operations to n^0.5 ---
#     # --- For e.g. n = 53, instead of iterating until < 53  :- ( for i in range(2, n) ),
#     # --- it run upto 53^0.5 = 7...(integer value). Thus, reduces the time and operation counts
#     i = 2
#     while i * i <= num:
#         if num % i == 0:
#             return False
#         i += 1

#     return True
# print(check_prime(221))



    
# def check_status(a, b, flag):
    
#     # if (a > 0 and b <= 0) or (a <= 0 or b > 0):
#     #     return flag == False
    
#     # if a < 0 and b < 0:
#     #     return flag == True
    
#     # return False

#     if a < 0 and b < 0:
#         return flag == True
          
#     elif (a < 0 and b >= 0) or (a >= 0 and b < 0):
#         return flag == False 
    
# print(check_status(-1, -1, True))

"""
For e.g. Print the sum of first n natural numbers. 1 + 2 + 3 + 4 +....+ n = result
1. INITIALIZE A VARIABLE 'RESULT' TO 0
2. START LOOP:
     UPDATE RESULT 
3. RETURN RESULT

"""
def sum_of_n(n):
    result = 0
    i = 1
    while i <= n:
        result += i
        i += 1
    return result

    # for i in range(1, n + 1):
    #     result += i
    # return result

print(sum_of_n(19))


        