class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        res = []
        for i in range(len(arr)):
            res.append(max(arr[i+1:], default=-1))
        return res