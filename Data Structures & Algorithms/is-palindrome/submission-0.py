class Solution:
    def isPalindrome(self, s: str) -> bool:
        arr_s = [x for x in s.lower() if x.isalnum()]
        return "".join(arr_s) == "".join(arr_s[::-1])