class Solution:
    def leftRightDifference(self, arr: List[int]) -> List[int]:
        ans=[]
        prefix1 = [0] * len(arr)
        prefix2 = [0] * len(arr)

        prefix1[0] = arr[0]
        prefix2[-1] = arr[-1]
                
        for i in range(1, len(arr)):
            prefix1[i] = prefix1[i-1] + arr[i]
        for i in range(-2, -len(arr)-1, -1):
            prefix2[i] = prefix2[i+1] + arr[i]

        for i in range(len(arr)):
            ans.append(abs(prefix1[i]-prefix2[i]))
        return ans

