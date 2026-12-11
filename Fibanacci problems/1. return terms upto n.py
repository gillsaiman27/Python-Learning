def fibanacci(n):
    current = 0
    nextnum = 1
    fib = []

    for i in range(0, n):
        fib.append(current)
        previous = current
        current = nextnum 
        nextnum = previous + current       

    return fib

def main():
    print("------------------------------------------------")
    n = int(input('How many numbers do you want to see: '))
    print(fibanacci(n))
    print("------------------------------------------------")

if __name__ == "__main__":
    main()

    