class Solution:
    def isPalindrome(self, s: str) -> bool:
        arr_s = [x for x in s.lower() if x.isalnum()]
        return arr_s == arr_s[::-1]