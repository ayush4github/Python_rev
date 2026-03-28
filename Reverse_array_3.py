class Solution:
    def reverse_Array(self, arr):
        if len(arr) == 0: # Note: returning array may break test cases in TCS NQT, if not explicitly mentioned.
            return "Empty array" 
        left = 0
        right = len(arr)-1

        for i in range(len(arr)//2):
            arr[left], arr[right] = arr[right], arr[left]
            left +=1
            right -=1
        return arr