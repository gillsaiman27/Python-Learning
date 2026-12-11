# def is_bal(brackets: str) -> bool:
#     stack = []
#     pairs = {')':'(', '}':'{', ']':'[', '>':'<'}

#     for ch in brackets: # brackets = [{()}]
#         if ch in pairs.values():
#             stack.append(ch)
#         elif ch in pairs.keys():
#             if not stack or stack[-1] != pairs[ch]:
#                 return False
#             stack.pop()
#         else:
#             return False
#     return len(stack) == 0

# b = input("Enter group of brackets: ")
# print(is_bal(b))  






# def brac_check(brackets) -> bool:
#     stack = []
#     pairs = {')':'(', ']':'[', '}':'{', '>':'<'}

#     for ch in brackets:
#         if ch in pairs.values():
#             stack.append(ch)
#         elif ch in pairs.keys():
#             if stack[-1] !=  pairs[ch] or not stack:
#                 return False
#             stack.pop()
#         else:
#             return False
#     return len(stack) == 0

# brac = input("Please enter a group of brackets: ")
# print(brac_check(brac))



def brac(brackets):
    stack = []
    pairs = {')':'(', ']':'[', '}':'{', '>':'<'}

    for x in brackets:
        if x in pairs.values():
            stack.append(x)
        elif x in pairs.keys():
            if not stack or stack[-1] != pairs[x]:
                return False
            stack.pop9()
        else:
            return False
    return len(stack) == 0

    