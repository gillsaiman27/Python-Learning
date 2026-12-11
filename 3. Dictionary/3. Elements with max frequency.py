def elements_with_max_frequency(lst):
    count = {}
    i = 0
    while i < len(lst):
        if lst[i] in count:
            count[lst[i]] += 1
        else:
            count[lst[i]] = 1
        i += 1

    max_frequency = 0
    for num, freqency in count.items():
        if freqency > max_frequency:
            max_frequency = freqency

    result = []
    for num in count:
        if count[num] == max_frequency:
            result.append(num)

    return max_frequency, result

def main():
    nums = [3, 5, 2, 4, 3, 5, 1]
    print()
    print(nums)
    highest_freq, nums = elements_with_max_frequency(nums)
    print("--------------------------------------------------")
    print(f"The following are numbers with maximum frequency {highest_freq}:\n{nums}")
    print("--------------------------------------------------\n")

if __name__ == "__main__":
    main()