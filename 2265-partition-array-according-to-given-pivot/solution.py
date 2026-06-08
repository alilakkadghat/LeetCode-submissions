class Solution:
    def pivotArray(self, arr: List[int], pivot: int) -> List[int]:
        
        
        if len(arr) <= 1:
            return arr

        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]

        return left + middle + right
