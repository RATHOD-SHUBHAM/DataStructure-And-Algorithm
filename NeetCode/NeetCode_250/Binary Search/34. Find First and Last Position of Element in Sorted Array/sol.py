class Solution:
    def bisect_left(self, nums, t, n):
        left = 0
        right = n

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] < t:
                left = mid + 1
            else:
                right = mid
        
        return left
    
    def bisect_right(self, nums, t, n):
        left = 0
        right = n

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] <= t:
                left = mid + 1
            else:
                right = mid
        
        return left

        
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)

        if n < 1:
            return [-1, -1]
        
        left_pos = self.bisect_left(nums, target, n)
        right_pos = self.bisect_right(nums, target, n)

        if left_pos == right_pos:
            return [-1, -1]
        else:
            return [left_pos, right_pos - 1]