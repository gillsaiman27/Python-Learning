def unique_elements(lst):
    count = {}
    i = 0 
    while i < len(lst):
        if lst[i] in count:
            count[lst[i]] += 1
        else:
            count[lst[i]] = 1
        i += 1
    
    result = []
    for num, freq in count.items():
        if freq == 1:
            result.append(num)
    
    return result 

def main():
    num = [2, 4, 1, 5, 4]
    print()
    print(num)
    print("----------------------------------------")
    print(f"The following are the unique elements: \n{unique_elements(num)}")
    print("----------------------------------------")

if __name__ == "__main__":
    main()
    
