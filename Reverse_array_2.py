class Solution:
    def reverse_Array(self, arr):
        if len(arr) == 0:
            return "Empty array" # Note: returning array may break test cases in TCS NQT, if not explicitly mentioned.
        left = 0
        right = len(arr)-1
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -=1
        return arr