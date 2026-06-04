class Solution:
    def maxScore(self, arr: List[int], k: int) -> int:
        window_sum = sum(arr[:k])
        ans = window_sum # 5

        for right in range(k-1, -1,-1): # right=0
            window_sum -= arr[right]      # 2 6 
            window_sum += arr[right - k]  # 2 6 5

            ans = max(ans, window_sum)

        return ans
