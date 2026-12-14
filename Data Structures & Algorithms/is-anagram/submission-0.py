class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq = defaultdict(int)
        for i in s:
            freq[i] += 1
        for i in t:
            if i in freq:
                freq[i] -= 1
            else:
                return False
        
        for i in freq:
            if freq[i] != 0:
                return False
        
        return True