def linear_search(arr, target):
    """
    Search for target by scanning each element one by one.
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    for index in range(len(arr)):
        # Compare current element with target
        if arr[index] == target:
            return index
    # Target not found
    return -1


if __name__ == "__main__":
    data = [4, 2, 7, 1, 9]
    print(linear_search(data, 7))   # Expected: 2
    print(linear_search(data, 10))  # Expected: -1
