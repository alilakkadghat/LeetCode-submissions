class Solution:
    def groupAnagrams(self, s: List[str]) -> List[List[str]]:

        freq1={}

        for word in s:
            sort_word="".join(sorted(word))
            if sort_word not in freq1:
                freq1[sort_word]=[word]
            else:
                freq1[sort_word].append(word)
        return list(freq1.values())
            
