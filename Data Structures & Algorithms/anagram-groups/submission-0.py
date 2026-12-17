from collections import Counter
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dictt = defaultdict(list)
        for i in strs:
            dictt[tuple(sorted(Counter(i).items()))].append(i)
        
        return [i for i in dictt.values()]