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


# 3. =========================================== 242. Valid Anagram ==========================================
# ---------------------------------------- Using Dictionary ----------------------------------------
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic_s = collections.defaultdict(int)
        for x in s:
            dic_s[x] += 1

        dic_t = collections.defaultdict(int)
        for x in t:
            dic_t[x] += 1

        return dic_s == dic_t

        s
"""
Follow up: What if the inputs contain Unicode characters? How would you adapt your solution to such a case?

The below solution works perfectly for the follow up
"""

# Tc & Sc: O(m+n)

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s = collections.Counter(s)
        
        count_t = collections.Counter(t)

        return count_s == count_t


# ---------------------------------------- Using Fixed size List ----------------------------------------

# Tc and Sc: O(1)
# Note: This wont work for unicode characters.

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # If lengths differ, they can't be anagrams
        if len(s) != len(t):
            return False
        
        # Create a fixed array of size 26 for 'a' to 'z'
        count = [0] * 26
        
        # Increment for characters in s, decrement for characters in t
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1
        
        # If all counts are 0, they're anagrams
        return all(c == 0 for c in count)
        # for c in count:
        #         if c != 0:
        #             return False
            
        #     return True

# 4. =========================================== 1. Two Sum ==========================================
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)

        dic = {}

        for i in range(n):
            diff = target - nums[i]

            if diff in dic:
                return [i, dic[diff]]
            
            dic[nums[i]] = i

# Time Complexity: O(S) where S = total number of characters across all strings
# Space Complexity: O(M) where M = length of the shortest string

# 5. =========================================== 14. Longest Common Prefix ==========================================
#  Note: A prefix must start from the beginning of each string. 

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        prefix = strs[0] # the max len of common prefix will be len of our smallest char in worst case

        lcp = ""

        for i in range(len(prefix)): # O(m)
            # Simulatenously iterate and compare each character
            for s in strs: # O(n)
                if i == len(s) or s[i] != prefix[i]:
                    return lcp
                
            lcp += prefix[i]
        
        return lcp


# ========================== ========================== ========================== ==========================

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        m = len(strs)

        ref = strs[0] # reference string
        n = len(ref)

        for x in range(n):
            for st in strs:
                # Check if reference string is bigger than current string
                # Check if the character of string are different
                if x >= len(st) or ref[x] != st[x]:
                    return ref[ : x]
        
        return ref

# 6. =========================================== 49. Group Anagrams ==========================================
# Tc: O(NKlogK) , N is the len of strs, and K is max length of each string
# Sc: O(NK)

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        letter_count = {}
        res = []

        for word in strs:
            sorted_word = tuple(sorted(word))


            # if sorted_word not in letter_count:
            #     letter_count[sorted_word] = []
            letter_count[sorted_word] = letter_count.get(sorted_word, [])
            letter_count[sorted_word].append(word)


        for values in letter_count.values():
            res.append(values)
        
        return res


# ========================================================================================s
   

# Tc: O(NKlogK) , N is the len of strs, and K is max length of each string
# Sc: O(NK)

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        n = len(strs)

        dic = collections.defaultdict(list)

        for ch in strs: # n
            key = sorted(ch) # KlogK

            dic[tuple(key)].append(ch)
        
        # return list(dic.values())
    
        op = []
        for key, val in dic.items():
            op.append(val)
        
        return op   

# ================================. Optimal Solution ========================================================s

# Tc: O(NK), n is len of string, K is max len of each string
# Sc: O(N)

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        n = len(strs)

        dic = {}

        for st in strs:
            ch = [0]  * 26

            for i in range(len(st)):
                ch[ord(st[i]) - ord('a')] += 1

            ch = tuple(ch)
            # if ch not in dic:
            #     dic[ch] = []
            dic[ch] = dic.get(ch, [])
            
            dic[ch].append(st)
        
        return list(dic.values())
        
        # op = []
        # for k, val in dic.items():
        #     op.append(val)
        
        # return op

# ================================. Optimal Solution: Using Collections ========================================================s

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        n = len(strs)

        dic = collections.defaultdict(list)

        for st in strs:
            ch = [0]  * 26

            for i in range(len(st)):
                ch[ord(st[i]) - ord('a')] += 1
            
            dic[tuple(ch)].append(st)
        
        return list(dic.values())
        # op = []
        # for k, val in dic.items():
        #     op.append(val)
        
        # return op



# 7. =========================================== 27. Remove Element ==========================================
# Tc: O(n) | Sc: O(1)

class Solution:
    def swap(self, i, j, nums):
        nums[i], nums[j] = nums[j], nums[i]
        
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)

        i = 0
        j = n - 1

        while i <= j:
            if nums[i] == val:
                self.swap(i, j, nums)
                j -= 1
            else:
                i += 1
        
        return i

"""
nums = [2, 1], val = 2
"""