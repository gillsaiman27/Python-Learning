# Generate first n even numbers and print them

def print_even_numbers(n):
    c = 0
    nx = 1
    evens = []

    while len(evens) < n:
        if c % 2 == 0:
            evens.append(c)
        c, nx = nx, c + nx
        i = len(evens)

    return evens

print(print_even_numbers(8))


