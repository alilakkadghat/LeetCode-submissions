class Solution:
    def totalFruit(self, f: List[int]) -> int:
        k=2
        left = 0
        freq = {}
        max_len = 0

        for right in range(len(f)):
                #Expand 
                # Creating dictionary
                if f[right] in freq:
                    freq[f[right]] += 1
                else:
                    freq[f[right]] = 1

                # freq[f[right]]=freq.get(f[right],0)+1       # add new element
                if len(freq)>k:
                        #Shrink
                        freq[f[left]] -= 1
                        if freq[f[left]]==0:
                            del freq[f[left]]
                        left+=1
                max_len=max(max_len,right-left+1)
        return max_len
