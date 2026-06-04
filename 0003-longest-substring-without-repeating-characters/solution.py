class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len=0
        left=0
        seen=set()

        for right in range(len(s)):
            # Expand
            while s[right] in seen:
                #Shrink
                seen.remove(s[left])
                left+=1
            seen.add(s[right])
            max_len = max(max_len, right - left + 1)
        return max_len
