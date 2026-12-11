def is_fibanacci(n):
    prev = 0 
    cur = 1
    if n == prev or n == cur:
        return True
    
    while cur < n:
        nex = prev + cur
        prev = cur
        cur = nex

    if cur == n:
        return True
   
    return False

print(is_fibanacci(19))