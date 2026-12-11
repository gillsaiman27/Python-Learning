def most_frequent(lst):
    count = {}
    for i in range(len(lst)):
        if lst[i] in count:
            count[lst[i]] += 1
        else:
            count[lst[i]] = 1

    max_freqency = 0
    most_freq_num = None
    for num, freq in count.items():
        if freq > max_freqency:
            max_freqency = freq
            most_freq_num = num
        
    return most_freq_num, max_freqency

def main():
    print()
    num_list = [2, 6, 3, 5, 3 ,1]
    print(num_list)
    print("--------------------------------------------------------------")
    result, max_freqency = most_frequent(num_list)
    print(f"Most frequent number: '{result}'\n       Its Occurance: '{max_freqency}'")
    print("--------------------------------------------------------------\n")

if __name__ == "__main__":
    main()  