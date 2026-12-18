class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix)-1
        found  = None
        while l <= r:
            mid = (l+r)//2
            if matrix[mid][0] > target:
                r = mid-1
            elif matrix[mid][-1] < target:
                l = mid+1
            else:
                found  = mid
                break
        if found is None:
            return False
        
        nums = matrix[found]
        l = 0
        r = len(nums)-1
        while l <= r:
            mid = (l+r)//2
            if nums[mid] > target:
                r = mid-1
            elif nums[mid] < target:
                l = mid+1
            else:
                return True
        return False




        