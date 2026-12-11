# n = 271006
# count = 0
# while n > 0:
#     n = n // 10
#     count += 1
# print(count)

n = 271006
rev = 0
while n > 0 :
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10
print(rev)