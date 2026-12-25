class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        sett = set()
        maxx, count = 0, 0

        for i in range(len(s)):
            if s[i] not in sett:
                sett.add(s[i])
                count += 1
            else:
                while s[i] in sett:
                    count -= 1
                    sett.remove(s[i-count-1])
                sett.add(s[i])
                count += 1
            maxx = max(count, maxx)

        return maxx