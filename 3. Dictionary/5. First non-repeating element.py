def first_non_repeating(lst):
    count = {}
    i = 0
    while i < len(lst):
        if lst[i] in count:
            count[lst[i]] += 1
        else:
            count[lst[i]] = 1
        i += 1

    for i in range(len(lst)):
        if count[lst[i]] == 1:
            return lst[i]
            
def main():
    num = [1, 6, 2, 2]
    print()
    print(num)
    print('-------------------------------------')
    print(f"First non-repeating element: {first_non_repeating(num)}")
    print('-------------------------------------\n')

if __name__ == "__main__":
    main()
