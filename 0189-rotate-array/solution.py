class Solution:
    def rotate(self, arr: List[int], k: int) -> None:
        n = len(arr)
        k =k%n
        arr.reverse()
        arr[:k] = reversed(arr[:k])
        arr[k:] = reversed(arr[k:])
