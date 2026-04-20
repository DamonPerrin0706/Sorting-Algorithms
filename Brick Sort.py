M1 = [97, 21, 63, 82, 81, 9, 11]
M2 = ['Tom', 'Damen', 'Alice', 'Jack', 'Mike', 'Ken']

# odd even sort ascending order
arrayA = [55, 69, 0, 52, 57, 5, 1, 39, 60, 53, 16, 88, 44, 38, 81, 67, 68, 96, 5, 56]
#student_id_norm: 10695381
#seed: 2058629366
#A_checksum: ad2b0de5
arrayB = [72, 63, 99, 81, 10, 15, 39, 15, 94, 95, 10, 99, 72, 94, 39, 69, 95, 63, 69, 81]
#B_checksum: dfb0cc37


def brick_sort_int(arr):
    is_sorted = False

    while not is_sorted:
        is_sorted = True

        # Odd phase.
        for odd in range(1, len(arr) - 1, 2):
            if arr[odd] > arr[odd + 1]:
                arr[odd], arr[odd + 1] = arr[odd + 1], arr[odd]
                is_sorted = False

        # Even phase
        for even in range(0, len(arr) - 1, 2):
            if arr[even] > arr[even + 1]:
                arr[even], arr[even + 1] = arr[even + 1], arr[even]
                is_sorted = False

    return arr


def brick_sort_names(arr):
    is_sorted = False

    while not is_sorted:
        is_sorted = True

        # Odd pass
        for odd in range(1, len(arr) - 1, 2):
            if arr[odd].lower() > arr[odd + 1].lower():
                arr[odd], arr[odd + 1] = arr[odd + 1], arr[odd]
                is_sorted = False

        # Even pass
        for even in range(0, len(arr) - 1, 2):
            if arr[even].lower() > arr[even + 1].lower():
                arr[even], arr[even + 1] = arr[even + 1], arr[even]
                is_sorted = False

    return arr


def main():
    print("Task 1.1 - Odd even sort\n")

    print("M1 before:", M1)
    print("M1 after: ", brick_sort_int(M1.copy()))
    print()

    print("M2 before:", M2)
    print("M2 after: ", brick_sort_names(M2.copy()))
    print()

    print("arrayA before:", arrayA)
    print("arrayA after: ", brick_sort_int(arrayA.copy()))
    print()

    print("arrayB before:", arrayB)
    print("arrayB after: ", brick_sort_int(arrayB.copy()))


main()
