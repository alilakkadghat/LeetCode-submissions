class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        for x in range(0,32):
            if n== 1<<x:
                return True
        return False

