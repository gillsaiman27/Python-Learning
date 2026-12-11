def count_char(s, c):
    count = 0
    
    # for i in range(len(s)):
    #     if c == s[i]:
    #         count += 1
    # return count
    
    i = 0
    while i < len(s):
        if c == s[i]:
            count += 1
        i += 1
    return count

print(count_char("saiman gill", 'l'))
