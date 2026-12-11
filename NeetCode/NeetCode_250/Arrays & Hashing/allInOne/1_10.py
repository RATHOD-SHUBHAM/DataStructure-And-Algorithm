# 1. =========================================== 1929. Concatenation of Array ==========================================
# Method 1
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []

        ans.extend(nums)
        ans.extend(nums)

        return ans
    
 # Method 2
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        nums.extend(nums)
        return nums
    
# Method 3
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums + nums
    
# Method 4
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums * 2

# 2. =========================================== 217. Contains Duplicate ==========================================
# Tc and Sc = O(n)
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(nums) != len(set(nums))
    
# ------------------------Dictionary-----------------------------------

# Tc and Sc = O(n)
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        dic = {}
        
        for i in range(len(nums)):
            if nums[i] in dic:
                return True
            dic[nums[i]] = 1
            
        return False
    
# ----------------------------Set-------------------------------    

# Tc | Sc: O(n)
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        storage = set()

        for val in nums:
            if val in storage:
                return True
            else:
                storage.add(val)
        
        return False

# 2.1. =========================================== 219. Contains Nearby Duplicate ==========================================
# Tc and Sc: O(n)

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        n = len(nums)

        dic = {}

        for i in range(n):

            # If the current element is alredy in dictionary : Duplicate 
            # Check the difference of their index
            if nums[i] in dic and abs(i - dic[nums[i]]) <= k:
                return True
            
            dic[nums[i]] = i # Store along with the index
        
        return False


# 2.2. =========================================== 220. Contains Duplicate III ==========================================
# Index constraint  → guaranteed by window size (eviction keeps it honest)
# Value constraint  → checked by bisect_left + range check

# Study Equation before solving
from bisect import bisect_left
from sortedcontainers import SortedSet

class Solution:
    def containsNearbyAlmostDuplicate(self, nums: List[int], indexDiff: int, valueDiff: int) -> bool:
        window = SortedSet() # Keep track of current number in window
        # Sort it because, Sorted lets us jump straight to the right spot, like we know every number to left is smaller and to right is bigger, atleast this gives us an idea


        ptr = 0 # this will help is shrink the window
        # this will point to element of nums and not window


        for num in nums:
            range = [num - valueDiff, num + valueDiff] # this we got from the equation we solved
            # so our range is num - valueDiff -------- x -------- num + valueDiff
                                # (low)                                (high)

            # lets choose the low
            pos = window.bisect_left(range[0]) # so this will tell us that, for sure that any number at or to the right of pos in window will be >= nums - valueDiff (low)

            # now we need to check if number is <= high
            if pos < len(window) and abs(num - window[pos]) <= valueDiff:
                return True

            # Add to window
            window.add(num)

            # Shrink window if needed
            if len(window) > indexDiff:
                window.remove(nums[ptr])
                ptr += 1
        
        return False


# ======================================== If we have to return indices ============================================
from bisect import bisect_left
from sortedcontainers import SortedSet

class Solution:
    def containsNearbyAlmostDuplicate(self, nums: list[int], indexDiff: int, valueDiff: int) -> bool:
        window = SortedSet() # (value, index)

        for i, num in enumerate(nums):
            range = [num - valueDiff, num + valueDiff]
            pos = window.bisect_left((range[0], -1)) 

            if pos < len(window) and abs(num - window[pos][0]) <= valueDiff:
                # return (window[pos][1], i)
                return True
            
            window.add((num, i))

            if len(window) > indexDiff:
                window.remove((nums[i - indexDiff], i - indexDiff))
        
        # return [-1, -1]
        return False
