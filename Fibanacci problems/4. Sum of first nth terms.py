def sum_fibanacci(n):
    current = 0
    coming = 1
    result = 0
    i = 1
    while i <= n:
        result += current
        current, coming = coming, current + coming
        i += 1
    return result

print(sum_fibanacci(10))