from collections import deque
class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        digits = deque(digits)
        carry = 1

        for i in range(len(digits)-1, -1, -1):
            val = digits[i] + carry
            carry = val // 10
            digits[i] = val % 10
            if carry and i == 0:
                digits.appendleft(carry)
        
        return list(digits)
