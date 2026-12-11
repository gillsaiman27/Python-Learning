def nth_fibanacci(n):
    current = 0
    nextnum = 1    

    for i in range(0, n - 1):
        current, nextnum = nextnum, current + nextnum    
    return current


def main():

    print("----------------------------------------------")
    n = int(input("Which term do you want to see: "))
    print(nth_fibanacci(n))
    print("----------------------------------------------")

if __name__ == "__main__":
    main()