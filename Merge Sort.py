# the total inversion count
# a sorted version of the array as a by-product of that same process
M1 = [97, 21, 63, 82, 81, 9, 11]


def getSplit(array):
    mid = len(array) // 2
    left = array[:mid]
    right = array[mid:]
    return left, right


def merge_sort(array):
    if len(array) <= 1:
        return array, 0, 0

    left, right = getSplit(array)
    leftSorted, leftComparisons, leftInversions = merge_sort(left)
    rightSorted, rightComparisons, rightInversions = merge_sort(right)

    merged = []
    comparisons = 0
    inversions = 0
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


merged, comparisons, inversions = merge_sort(M1)
print("Merged sort:", merged)
print("Comparisons:", comparisons)
print("Inversions:", inversions)
