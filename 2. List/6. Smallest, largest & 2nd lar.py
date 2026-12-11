def find_min_max_second(num):
    smallest = num[0]
    largest = 0
    second = 0
    print(second)

    for nums in num:
        if nums > largest:
            second = largest
            largest = nums
        elif nums > second and nums != largest:
            second = nums

        if nums < smallest:
            smallest = nums

    return largest, smallest, second

def main():
    num_list = [5,3,10,2,6]
    largest, smallest, second = find_min_max_second(num_list)
    print(f"Largest number in {num_list} is '{largest}'")
    print(f"Smallest number in {num_list} is '{smallest}'")
    print(f"Second largest number in {num_list} is '{second}'")

if __name__ == "__main__":
    main()

