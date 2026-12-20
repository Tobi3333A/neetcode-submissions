class Solution:
    def calPoints(self, operations: List[str]) -> int:
        arr = []

        for i in operations:
            if i != "+" and i != "C" and i != "D":
                arr.append(int(i))
            elif i == "+":
                arr.append(arr[-1] + arr[-2])
            elif i == "C":
                arr.pop()
            else:
                arr.append(arr[-1]*2)
        
        return sum(arr)