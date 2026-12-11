n = "simon gill"
# rev = ""
# for i in range(len(n) - 1, -1, -1):
#     rev += n[i]
# print(rev)

vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']

count = 0
vow = ''
cons = ''

i = 0
while i < len(n):
    if n[i] in vowels:
        vow += n[i]
        count += 1
    else:
        cons += n[i]
    i += 1

# for i in range(len(n)):
#     if n[i] in vowels:
#         vow += n[i]
#         count += 1
#     else:
#         cons += n[i]
print(vow)
print(cons)
print(count)