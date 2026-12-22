class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        inc = 1
        num = 0
        while digits:
            num += inc*digits.pop()
            inc *= 10
        
        return list(str(num+1))