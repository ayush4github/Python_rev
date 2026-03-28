class Solution:
    def reverse_Array(self, arr):
        if len(arr) == 0:
            return "Empty array" # Note: returning array may break test cases in TCS NQT, if not explicitly mentioned.
        return arr[::-1]