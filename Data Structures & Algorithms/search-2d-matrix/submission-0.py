class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left, right = 0, len(matrix) - 1
        n = len(matrix[0]) - 1

        while left <= right:
            mid = (left + right)//2
            if matrix[mid][n] < target:
                left = mid + 1
            elif matrix[mid][n] > target:
                l, r = 0, n
                while l <= r:
                    midd = (l+r)//2
                    if matrix[mid][midd] < target:
                        l = midd + 1
                    elif matrix[mid][midd] > target:
                        r = midd - 1
                    else:
                        return True
                right = mid - 1
            else:
                return True
        
        return False