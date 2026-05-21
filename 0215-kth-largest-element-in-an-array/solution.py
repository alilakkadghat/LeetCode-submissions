import heapq


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        h = []

        for x in nums:
            heapq.heappush(h, x)

        return heapq.nlargest(k,h)[-1]

