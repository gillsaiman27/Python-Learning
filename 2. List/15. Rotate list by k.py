def rotate_arr(arr, k):
    n = len(arr)
    k_temp = k

    if (k >= n):
        k = k % n

    print(f"Requested Shift(s) : {k_temp}")
    print(f"Effective shift(s) : {k}")

    while (k > 0):
        temp = arr[n - 1]

        for i in range(n - 1, 0, -1):
            arr[i] = arr[i - 1]

        arr[0] = temp
        k -= 1

def main():
    arr = [1, 2, 3, 4, 5]
    print("\n------------------------------------------------------")
    k = 3

    print(f"Original Array     : {arr}")
    rotate_arr(arr, k)
    print(f"Rotated Array      : {arr}")
    print("------------------------------------------------------")

if __name__ == "__main__":
    main()
