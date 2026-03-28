class Solution:
    def reverse_Array(self, arr):
        if len(arr) == 0:
            return "Empty array"
        n = len(arr)
        for i in range(n//2):
            arr[i], arr[n-1-i] == arr[n-1-i], arr[i]
        return arr