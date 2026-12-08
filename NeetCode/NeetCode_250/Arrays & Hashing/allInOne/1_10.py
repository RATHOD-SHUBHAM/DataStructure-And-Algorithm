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