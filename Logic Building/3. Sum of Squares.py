def sum_of_square(n):
    
    return sum([i**2 for i in range(1, n+1)])


def main():
    num = int(input("Please enter a number: "))
    print(f"Sum of squared of first '{num}' number: {sum_of_square(num)}")

if __name__ == "__main__":
    main()