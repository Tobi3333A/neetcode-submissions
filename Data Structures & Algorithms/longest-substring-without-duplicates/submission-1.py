class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        sett = set()
        maxx, count = 0, 0

        for i in range(len(s)):
            while s[i] in sett:
                count -= 1
                sett.remove(s[i-count-1])
            sett.add(s[i])
            count += 1
            maxx = max(count, maxx)

        return maxx