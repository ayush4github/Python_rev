class Solution:
    def largest_and_second_largest(self, arr):
        if len(arr) == 0:
            return none, none
        if len(arr) == 1:
            return arr[0], None
        largest = second_largest = float('-inf')
        for element in arr:
            if element > largest:
                second_largest = largest
                largest = element
            elif element > second_largest and element != largest:
                second_largest = element
        if second_largest == float('-inf'):
            return largest, None
        return largest, second_largest