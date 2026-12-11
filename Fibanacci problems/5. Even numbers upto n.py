# Generate Fibonacci numbers in the value interval [0, n], and extract the even ones

def print_even_fibanacci_nums(n):
    current = 0
    nextnum = 1 
    evens = []

    while current <= n:
        if current % 2 == 0:
            evens.append(current)

        current, nextnum = nextnum, current + nextnum

    return evens, len(evens)

evens, occ = print_even_fibanacci_nums(700)
print(evens)
print(occ)




        