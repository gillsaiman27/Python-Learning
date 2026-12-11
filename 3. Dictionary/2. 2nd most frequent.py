def second_most_frequent(lst):
    count = {}
    i = 0
    while i < len(lst):
        if lst[i] in count: 
            count[lst[i]] += 1
        else: 
            count[lst[i]] = 1
        i += 1
    
    most = 0
    sec_most = 0
    most_freq = float('-inf')
    second_most_frequency = float('-inf')

    for num, freq in count.items():
        if freq > most_freq:
            second_most_frequency = most_freq
            most_freq = freq

            sec_most = most
            most = num
            
        elif freq > second_most_frequency and freq != most_freq:
            second_most_frequency = freq
            sec_most = num

    return sec_most, second_most_frequency
    
        
def main():
    nums = [2, 3, 1, 2, 5, 2, 3]
    sec_max_num, sec_max_freq = second_most_frequent(nums)
    print("-------------------------------------------------------------------------------------------")
    print(f"Second most frequent number: {sec_max_num}\nIt appears '{sec_max_freq}' times")
    print("-------------------------------------------------------------------------------------------")

if __name__ == "__main__":
    main()
