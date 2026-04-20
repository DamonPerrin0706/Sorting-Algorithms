from random import randint
import time


def getArray():
    try:
        size = int(input("Select Size of Array used on algorithms: "))
    except ValueError:
        print("Invalid input")
        return getArray()

    if size <= 0:
        print("Size must be greater than 0")
        return getArray()

    newList = [randint(1, 100) for _ in range(size)]
    return newList, len(newList)


class obs12:
    @staticmethod
    def getLastSwapped(oddSwapped=None, evenSwapped=None):
        if oddSwapped is None and evenSwapped is None:
            return None
        elif oddSwapped is None:
            return evenSwapped[1]
        elif evenSwapped is None:
            return oddSwapped[1]
        else:
            return max(oddSwapped[1], evenSwapped[1])

    @staticmethod
    def getFirstSwapped(oddSwapped=None, evenSwapped=None):
        if oddSwapped is None and evenSwapped is None:
            return None
        elif oddSwapped is None:
            return evenSwapped[0]
        elif evenSwapped is None:
            return oddSwapped[0]
        else:
            return min(oddSwapped[0], evenSwapped[0])

    @staticmethod
    def brick_sort_int(arr, size, lastSwapped=None, firstSwapped=None):
        comparisons = 0
        startTime = time.perf_counter()

        is_sorted = False
        while not is_sorted:
            oddSwapped = None
            evenSwapped = None
            oddSwappedFirst = None
            evenSwappedFirst = None
            is_sorted = True

            if firstSwapped is None:
                oddStart = 1
                evenStart = 0
            else:
                if firstSwapped % 2 == 1:
                    oddStart = firstSwapped
                else:
                    oddStart = firstSwapped - 1

                if firstSwapped % 2 == 0:
                    evenStart = firstSwapped
                else:
                    evenStart = firstSwapped - 1

                if oddStart < 1:
                    oddStart = 1
                if evenStart < 0:
                    evenStart = 0

            if lastSwapped is None:
                endLimit = len(arr) - 1
            else:
                endLimit = lastSwapped + 1
                if endLimit > len(arr) - 1:
                    endLimit = len(arr) - 1

            for odd in range(oddStart, endLimit, 2):
                comparisons += 1
                if arr[odd] > arr[odd + 1]:
                    arr[odd], arr[odd + 1] = arr[odd + 1], arr[odd]
                    is_sorted = False
                    oddSwapped = [odd, odd + 1]
                    if oddSwappedFirst is None:
                        oddSwappedFirst = [odd, odd + 1]

            for even in range(evenStart, endLimit, 2):
                comparisons += 1
                if arr[even] > arr[even + 1]:
                    arr[even], arr[even + 1] = arr[even + 1], arr[even]
                    is_sorted = False
                    evenSwapped = [even, even + 1]
                    if evenSwappedFirst is None:
                        evenSwappedFirst = [even, even + 1]

            lastSwapped = obs12.getLastSwapped(oddSwapped, evenSwapped)
            firstSwapped = obs12.getFirstSwapped(oddSwappedFirst, evenSwappedFirst)

        endTime = time.perf_counter()
        runtime_ms = (endTime - startTime) * 1000
        return arr, comparisons, runtime_ms


class obs1:
    @staticmethod
    def getLastSwapped(oddSwapped=None, evenSwapped=None):
        if oddSwapped is None and evenSwapped is None:
            return None
        elif oddSwapped is None:
            return evenSwapped[1]
        elif evenSwapped is None:
            return oddSwapped[1]
        else:
            return max(oddSwapped[1], evenSwapped[1])

    @staticmethod
    def brick_sort_int(arr, lastSwapped=None):
        comparisons = 0
        startTime = time.perf_counter()

        is_sorted = False
        while not is_sorted:
            oddSwapped = None
            evenSwapped = None
            is_sorted = True

            if lastSwapped is None:
                endLimit = len(arr) - 1
            else:
                endLimit = min(len(arr) - 1, lastSwapped)

            for odd in range(1, endLimit, 2):
                comparisons += 1
                if arr[odd] > arr[odd + 1]:
                    arr[odd], arr[odd + 1] = arr[odd + 1], arr[odd]
                    is_sorted = False
                    oddSwapped = [odd, odd + 1]

            for even in range(0, endLimit, 2):
                comparisons += 1
                if arr[even] > arr[even + 1]:
                    arr[even], arr[even + 1] = arr[even + 1], arr[even]
                    is_sorted = False
                    evenSwapped = [even, even + 1]

            lastSwapped = obs1.getLastSwapped(oddSwapped, evenSwapped)

        endTime = time.perf_counter()
        runtime_ms = (endTime - startTime) * 1000
        return arr, comparisons, runtime_ms


def brick_sort_int(arr, size):
    comparisons = 0
    startTime = time.perf_counter()

    is_sorted = False
    while not is_sorted:
        is_sorted = True

        for odd in range(1, len(arr) - 1, 2):
            comparisons += 1
            if arr[odd] > arr[odd + 1]:
                arr[odd], arr[odd + 1] = arr[odd + 1], arr[odd]
                is_sorted = False

        for even in range(0, len(arr) - 1, 2):
            comparisons += 1
            if arr[even] > arr[even + 1]:
                arr[even], arr[even + 1] = arr[even + 1], arr[even]
                is_sorted = False

    endTime = time.perf_counter()
    runtime_ms = (endTime - startTime) * 1000
    return arr, comparisons, runtime_ms


class getMergeSort:
    @staticmethod
    def getSplit(array):
        mid = len(array) // 2
        left = array[:mid]
        right = array[mid:]
        return left, right

    @staticmethod
    def mergeSort(array):
        startTime = time.perf_counter()
        merged, comparisons, inversions = getMergeSort._mergeSort(array)
        endTime = time.perf_counter()
        runtime_ms = (endTime - startTime) * 1000
        return merged, comparisons, runtime_ms

    @staticmethod
    def _mergeSort(array):
        comparisons = 0
        inversions = 0

        if len(array) <= 1:
            return array, 0, 0

        left, right = getMergeSort.getSplit(array)
        leftSorted, leftComparisons, leftInversions = getMergeSort._mergeSort(left)
        rightSorted, rightComparisons, rightInversions = getMergeSort._mergeSort(right)

        merged = []
        i = 0
        j = 0

        while i < len(leftSorted) and j < len(rightSorted):
            comparisons += 1
            if leftSorted[i] <= rightSorted[j]:
                merged.append(leftSorted[i])
                i += 1
            else:
                merged.append(rightSorted[j])
                inversions += len(leftSorted) - i
                j += 1

        while i < len(leftSorted):
            merged.append(leftSorted[i])
            i += 1

        while j < len(rightSorted):
            merged.append(rightSorted[j])
            j += 1

        comparisons += leftComparisons + rightComparisons
        inversions += leftInversions + rightInversions
        return merged, comparisons, inversions


def selectionSort(aList, size):
    comparisons = 0
    startTime = time.perf_counter()

    for i in range(size):
        least = i
        for j in range(i + 1, size):
            comparisons += 1
            if aList[j] < aList[least]:
                least = j
        if least != i:
            aList[i], aList[least] = aList[least], aList[i]

    endTime = time.perf_counter()
    runtime_ms = (endTime - startTime) * 1000
    return aList, comparisons, runtime_ms


def quickSort(arr, size, left=0, right=None):
    startTime = time.perf_counter()
    comparisons = 0

    if right is None:
        right = len(arr) - 1

    arr, comparisons = quickSortHelper(arr, left, right, comparisons)

    endTime = time.perf_counter()
    runtime_ms = (endTime - startTime) * 1000
    return arr, comparisons, runtime_ms


def quickSortHelper(arr, left, right, comparisons):
    if left < right:
        pivot_index, comparisons = partition(arr, left, right, comparisons)
        arr, comparisons = quickSortHelper(arr, left, pivot_index - 1, comparisons)
        arr, comparisons = quickSortHelper(arr, pivot_index + 1, right, comparisons)
    return arr, comparisons


def partition(arr, left, right, comparisons):
    pivot = arr[right]
    i = left - 1

    for j in range(left, right):
        comparisons += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[right] = arr[right], arr[i + 1]
    return i + 1, comparisons


def insertionSort(aList, size):
    comparisons = 0
    startTime = time.perf_counter()

    for i in range(1, size):
        key = aList[i]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if aList[j] > key:
                aList[j + 1] = aList[j]
                j -= 1
            else:
                break

        aList[j + 1] = key

    endTime = time.perf_counter()
    runtime_ms = (endTime - startTime) * 1000
    return aList, comparisons, runtime_ms


def heapify(arr, size, i, comparisons=0):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < size:
        comparisons += 1
        if arr[left] > arr[largest]:
            largest = left

    if right < size:
        comparisons += 1
        if arr[right] > arr[largest]:
            largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        arr, comparisons = heapify(arr, size, largest, comparisons)

    return arr, comparisons


def buildHeap(arr, size):
    comparisons = 0
    startIndex = (size // 2) - 1
    for i in range(startIndex, -1, -1):
        arr, comparisons = heapify(arr, size, i, comparisons)
    return arr, comparisons


def heapSort(arr, size):
    comparisons = 0
    startTime = time.perf_counter()

    arr, buildComparisons = buildHeap(arr, size)
    comparisons += buildComparisons

    for i in range(size - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        arr, heapComparisons = heapify(arr, i, 0, 0)
        comparisons += heapComparisons

    endTime = time.perf_counter()
    runtime_ms = (endTime - startTime) * 1000
    return arr, comparisons, runtime_ms


def pressEnter():
    userInput = input("Press enter to continue")
    if userInput == "":
        return True
    return pressEnter()


def runAllAlgorithms(arr, size):
    results = []
    algorithms = [
        ("Selection Sort", lambda a: selectionSort(a, size)),
        ("Heap Sort", lambda a: heapSort(a, size)),
        ("Quick Sort", lambda a: quickSort(a, size)),
        ("Merge Sort", lambda a: getMergeSort.mergeSort(a)),
        ("Insertion Sort", lambda a: insertionSort(a, size)),
        ("Odd-Even Sort", lambda a: brick_sort_int(a, size)),
        ("Obs1 Odd-Even Sort", lambda a: obs1.brick_sort_int(a, None)),
        ("Obs1&2 Odd-Even Sort", lambda a: obs12.brick_sort_int(a, size)),
    ]

    for name, sort_func in algorithms:
        arrcopy = arr.copy()
        sortedArray, comparisons, runtime = sort_func(arrcopy)
        results.append([name, size, comparisons, runtime])

    return results


def generateComparisonTable(results, trialNum):
    print(f"\n=== Trial {trialNum} Results ===")
    print(f"{'|Sorting algorithm':<30}{'|Array size':<15}{'|Num. of comparisons':<25}{'|Run time (ms)':<20}")
    print("-" * 90)
    for row in results:
        name, size, comparisons, runtime = row
        print(f"{name:<30}{size:<15}{comparisons:<25}{runtime:<15.6f}")


def generateComparisonTableAvg(total):
    print("\n=== Avg Results ===")
    print(f"{'|Sorting algorithm':<30}{'|Avg no. of Comparisons':<25}{'|Run time (ms)':<20}")
    print("-" * 90)

    for algorithmName, algorithmValues in total.items():
        sumComparisons = 0
        sumRuntime = 0

        for comparisons, runtime in algorithmValues:
            sumComparisons += comparisons
            sumRuntime += runtime

        avgComparisons = sumComparisons / len(algorithmValues)
        avgRuntime = sumRuntime / len(algorithmValues)

        print(f"{algorithmName:<30}{avgComparisons:<25.2f}{avgRuntime:<15.6f}")


def testIndividualAlgorithm():
    arr, size = getArray()

    while True:
        print("1. Test selection sort algorithm")
        print("2. Test heap sort algorithm")
        print("3. Test quick sort algorithm (pivot = last element)")
        print("4. Test merge sort algorithm")
        print("5. Test insertion sort algorithm")
        print("6. Test Odd-Even sort algorithm")
        print("7. Test Obs1 Odd-Even sort algorithm")
        print("8. Test Obs1&2 Odd-Even sort algorithm")
        print("0. Return")

        try:
            userInput = int(input())
        except ValueError:
            print("invalid input")
            continue

        if userInput == 1:
            arrcopy = arr.copy()
            sortedArray, comparisons, runtime = selectionSort(arrcopy, size)
            print("Selection Sort Sorted Array:", sortedArray, "\nComparisons:", comparisons, "\nRuntime:", runtime)
            pressEnter()
            break

        elif userInput == 2:
            arrcopy = arr.copy()
            sortedArray, comparisons, runtime = heapSort(arrcopy, size)
            print("Heap Sort Sorted Array:", sortedArray, "\nComparisons:", comparisons, "\nRuntime:", runtime)
            pressEnter()
            break

        elif userInput == 3:
            arrcopy = arr.copy()
            sortedArray, comparisons, runtime = quickSort(arrcopy, size)
            print("Quick Sort Sorted Array:", sortedArray, "\nComparisons:", comparisons, "\nRuntime:", runtime)
            pressEnter()
            break

        elif userInput == 4:
            arrcopy = arr.copy()
            merged, comparisons, runtime_ms = getMergeSort.mergeSort(arrcopy)
            print("Merge Sort Sorted Array:", merged, "\nComparisons:", comparisons, "\nRuntime:", runtime_ms)
            pressEnter()
            break

        elif userInput == 5:
            arrcopy = arr.copy()
            sortedArray, comparisons, runtime = insertionSort(arrcopy, size)
            print("Insertion Sort Sorted Array:", sortedArray, "\nComparisons:", comparisons, "\nRuntime:", runtime)
            pressEnter()
            break

        elif userInput == 6:
            arrcopy = arr.copy()
            sortedArray, comparisons, runtime = brick_sort_int(arrcopy, size)
            print("Brick Sorted Array:", sortedArray, "\nComparisons:", comparisons, "\nRuntime:", runtime)
            pressEnter()
            break

        elif userInput == 7:
            arrcopy = arr.copy()
            sortedArray, comparisons, runtime = obs1.brick_sort_int(arrcopy, None)
            print("Brick Sorted Array obs1:", sortedArray, "\nComparisons:", comparisons, "\nRuntime:", runtime)
            pressEnter()
            break

        elif userInput == 8:
            arrcopy = arr.copy()
            sortedArray, comparisons, runtime = obs12.brick_sort_int(arrcopy, size)
            print("Brick Sorted Array obs1&2:", sortedArray, "\nComparisons:", comparisons, "\nRuntime:", runtime)
            pressEnter()
            break

        elif userInput == 0:
            break

        else:
            print("invalid input")


def testMultipleAlgorithms():
    total = {
        "Selection Sort": [],
        "Heap Sort": [],
        "Quick Sort": [],
        "Merge Sort": [],
        "Insertion Sort": [],
        "Odd-Even Sort": [],
        "Obs1 Odd-Even Sort": [],
        "Obs1&2 Odd-Even Sort": [],
    }

    arr, size = getArray()

    for trial in range(5):
        if trial == 0:
            baseArray = arr.copy()
        else:
            baseArray = [randint(1, 100) for _ in range(size)]

        print(f"\nTrial {trial + 1}\n")
        results = runAllAlgorithms(baseArray, size)

        for name, currentSize, comparisons, runtime in results:
            total[name].append([comparisons, runtime])

        generateComparisonTable(results, trial + 1)

    generateComparisonTableAvg(total)
    pressEnter()


def main():
    while True:
        print("1. Test an individual sorting algorithm")
        print("2. Test multiple sorting algorithms (benchmark mode)")
        print("0. Exit")

        try:
            userInput = int(input())
        except ValueError:
            print("invalid input")
            continue

        if userInput == 1:
            testIndividualAlgorithm()
        elif userInput == 2:
            testMultipleAlgorithms()
        elif userInput == 0:
            break
        else:
            print("invalid input")


main()
