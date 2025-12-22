#Sort 0s, 1s, and 2s
class Solution:
    def sort012(self, arr):
        arr.sort()
        return arr

if __name__ == "__main__":
    # Example array with 0s, 1s, and 2s
    my_array = [0, 1, 2, 0, 1, 2, 2, 1, 0]
    
    # Create an instance of the Solution class
    sol = Solution()
    
    # Call the sort012 method and store the result
    sorted_array = sol.sort012(my_array)
    
    # Print the sorted array
    print(f"Sorted array: {sorted_array}")


 #Binary Search
class Solution:
    def binarysearch(self, arr, k):
        left = 0
        right = len(arr) - 1
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == k:
                return mid
            elif arr[mid] < k:
                left = mid + 1
            else:
                right = mid - 1
        return -1