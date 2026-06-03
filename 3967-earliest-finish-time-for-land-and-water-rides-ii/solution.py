class Solution:
    def earliestFinishTime(self, lst, ldu, wst, wdu):
        ans = float("inf")
        mln=float("inf")
        mwn=float("inf")

        for i in range(len(lst)):
            mln= min(mln,lst[i] + ldu[i])
            
        for j in range(len(wst)):
             ans = min(ans, max(mln, wst[j]) + wdu[j])

        for i in range(len(wst)):
            mwn = min(mwn,wst[i] + wdu[i])
            
        for j in range(len(lst)):
            ans = min(ans, max(mwn, lst[j]) + ldu[j])

        return ans
