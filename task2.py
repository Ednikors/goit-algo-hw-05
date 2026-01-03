def binary_search(arr, target):
    """
    Binary search for sorted array with float numbers.
    Finds the upper bound - smallest element >= target.

    Parameters:
        arr(list): Sorted array of float numbers
        target(float): Value to search for

    Returns:
        tuple: (iterations_count, upper_bound)
               - iterations_count: number of iterations performed
               - upper_bound: smallest element >= target, or None if not exists
    """
    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound = None
    
    # handle empty array
    if len(arr) == 0:
        return (0, None)
    
    # if target is greater than max element
    if target > arr[-1]:
        return (1, None)
    
    while left <= right:
        iterations += 1
        mid = (left + right) // 2
        
        if arr[mid] == target:
            # exact match found
            return (iterations, arr[mid])
        elif arr[mid] < target:
            # search in right half
            left = mid + 1
        else:
            # arr[mid] > target, this could be upper bound
            upper_bound = arr[mid]
            # search in left half for smaller upper bound
            right = mid - 1
    
    return (iterations, upper_bound)


if __name__ == "__main__":
    # test array
    arr = [0.1, 0.5, 1.3, 2.5, 3.8, 5.2, 7.1, 9.0, 12.5, 15.0]
    
    print("=" * 50)
    print("Binary Search for Float Array")
    print("=" * 50)
    print(f"Array: {arr}")
    print("-" * 50)
    
    # test cases
    test_values = [2.5, 3.0, 0.1, 15.0, 20.0, -1.0, 6.0]
    
    for target in test_values:
        iterations, upper_bound = binary_search(arr, target)
        print(f"Target: {target:>5} -> Iterations: {iterations}, Upper bound: {upper_bound}")
    
    print("=" * 50)