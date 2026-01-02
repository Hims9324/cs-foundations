def binary_search(arr, target):
    """
    Binary search on a sorted array.
    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    low = 0
    high = len(arr) - 1

    # Invariant: if target exists, it lies between low and high
    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            # Discard left half
            low = mid + 1
        else:
            # Discard right half
            high = mid - 1

    # Target not found
    return -1


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9, 11]
    print(binary_search(data, 7))   # Expected: 3
    print(binary_search(data, 4))   # Expected: -1

