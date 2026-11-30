# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def findPeak(self, arr, n):
        left = 0
        right = n - 1

        while left < right:
            mid = left + (right - left) // 2

            if arr.get(mid) < arr.get(mid + 1):
                # this cannot be the peak, peak lies to the right side of mid
                left = mid + 1
            else:
                # arr[mid] > arr[mid + 1] this could potentially be the peak, so lets explore more
                right = mid
        
        # since i am doing left<right: will return left, as mid can get stale
        return left
        # When while left < right ends, the answer is left (which equals right). mid is just the last midpoint you computed, and it can be stale.

    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        n = mountainArr.length()

        # get the peak
        peak_idx = self.findPeak(mountainArr, n)

        # find the target : left half
        left = 0
        right = peak_idx

        while left <= right:
            mid = left + (right - left) // 2

            mid_ele = mountainArr.get(mid) # we have limited number of get call, to prevent overwhelming the func call, lets save it in var

            if mid_ele == target:
                return mid
            
            elif mid_ele > target:
                right = mid - 1
            
            else:
                left = mid + 1
        

        # find the target : right half
        left = peak_idx + 1
        right = n - 1

        while left <= right:
            mid = left + (right - left) // 2

            mid_ele = mountainArr.get(mid) # we have limited number of get call, to prevent overwhelming the func call, lets save it in var

            if mid_ele == target:
                return mid
            
            elif mid_ele > target:
                left = mid + 1
            
            else:
                right = mid - 1
        

        # if its found no where, then return -1
        return -1
        
        

