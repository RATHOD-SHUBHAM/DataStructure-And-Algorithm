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


# 8.1 =========================================== 169. Majority Element ===========================================
# Freq Sort Logic

# Tc:O(n) | Sc: O(n)

from collections import Counter
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)

        count = collections.Counter(nums)

        freq = [-math.inf] * (n+1)
        for key, cnt in count.items():
            freq[cnt] = key
        

        for ele in reversed(freq):
            if ele == -math.inf:
                continue
            else:
                return ele
# ---------------------------------------------------------------------------------------------------
# Tc and Sc: O(n)

from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count_array = Counter(nums)

        maj_val = max(count_array.values())

        for key, val in count_array.items():
            if val == maj_val:
                return key
# ---------------------------------------------------------------------------------------------------
# Boyer-Moore Logic: Tc: O(n) | Sc: O(1)

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        maj_ele = nums[0]

        vote = 0

        for num in nums:
            if vote == 0:
                maj_ele = num
            
            if num == maj_ele:
                vote += 1
            else:
                vote -= 1

        return maj_ele

# ---------------------------------------------------------------------------------------
"""
Can you answer this:

Why does this algorithm only work because the majority element is guaranteed to appear more than n/2 times?
What would happen if there was no majority element?

This is a common follow-up interview question — worth thinking about! 🤔

"""
# Tc: O(n) | Sc: O(1)

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)

        count = 0 # polling
        maj_ele = -math.inf

        for i in range(n):
            if count == 0:
                maj_ele = nums[i]
                count += 1
            
            else:
                if nums[i] == maj_ele:
                    count += 1
                else:
                    count -= 1
        
        # return maj_ele
        
        # The second pass is a verification step — if no majority element exists, you return None implicitly instead of a wrong answer.
        counter = 0
        for num in nums:
            if maj_ele == num:
                counter += 1
        
        if counter > (n/2):
            return maj_ele 
        
## Same as above but with a different implementation of the second pass
# Tc: O(n) | Sc: O(1)
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)

        count = 0 # polling
        maj_ele = nums[0]

        for num in nums:
            if count == 0:
                maj_ele = num
                
            # Voting
            if num == maj_ele:
                count += 1
            else:
                count -= 1
        
        # The second pass is a verification step — if no majority element exists, you return None implicitly instead of a wrong answer.
        cnt_maj_ele = nums.count(maj_ele)

        if cnt_maj_ele > (n/2):
            return maj_ele


# 8.2 =========================================== 229. Majority Element II ===========================================
# Tc and Sc: O(n)
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n = len(nums)

        count_array = Counter(nums)

        op = []
        for cnt, freq in count_array.items():
            if freq > n/3:
                op.append(cnt)
        
        return op

# ---------------------------------------: Boyer-Moore Logic :------------------------------------------------------------

"""
For an array of length n:

There can be at most one majority element which is more than ⌊n/2⌋ times.
There can be at most two majority elements which are more than ⌊n/3⌋ times.
There can be at most three majority elements which are more than ⌊n/4⌋ times.

So, There can be at most k-1 majority elements which are more than ⌊n/k⌋ times.
"""

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)

        count_1 = 0
        mode_1 = 0

        count_2 = 0
        mode_2 = 0

        for i in range(n):
            # Check if the number is not same as second number
            if count_1 == 0 and nums[i] != mode_2:
                mode_1 = nums[i]
            
            # Check if the number is not same as first number
            if count_2 == 0 and nums[i] != mode_1:
                mode_2 = nums[i]

            
            ## Voting
            # if the number is same increase count
            if nums[i] == mode_1:
                count_1 += 1
            
            elif nums[i] == mode_2:
                count_2 += 1
            
            # If number is not same decrease count
            else:
                count_1 -= 1
                count_2 -= 1
            
            # Saftey: if in case count goes less than 0: which will not happen but still reset it back
            if count_1 < 0:
                count_1 = 0
            if count_2 < 0:
                count_2 = 0
        


        ## Verification

        # Get the maj elements and its count
        maj_1 = maj_2 = 0
        for num in nums:
            if num == mode_1:
                maj_1 += 1
            elif num == mode_2:
                maj_2 += 1
        

        # Check if the maj element's count are greater than n / 3
        op = []
        if maj_1 > (n // 3):
            op.append(mode_1)
        if maj_2 > (n // 3):
            op.append(mode_2)
        

        return op


# ---------------------------------------: Misra-Gries generalization of Boyer-Moore. :------------------------------------------------------------

"""
Three branches:
1. already tracked: count it
2. free slot: start tracking it
3. no room: cancel
    - decrement every count — the core BM voting step
    - drop zeros
"""

class Solution:
    def generalized_majority_Element(self, nums, k=3):
        n = len(nums)
        candidates = {}  # {candidate: count}

        # The three branches
        for num in nums:
            
            # 1. already tracked: count it
            if num in candidates: 
                candidates[num] += 1
            
            # 2. free slot: start tracking it
            elif len(candidates) < k - 1:
                candidates[num] = 1
            
            # 3. no room: cancel
            else:
                # decrement every count — the core BM voting step
                candidates = {c: cnt - 1 for c, cnt in candidates.items()}
                
                # drop zeros
                candidates = {c: cnt for c, cnt in candidates.items() if cnt > 0}

        # Verification pass
        return [
            c for c in candidates
            if nums.count(c) > n // k
        ]

    def majorityElement(self, nums: List[int]) -> List[int]:
        return self.generalized_majority_Element(nums, k=3)


# 9 =========================================== 705. Design HashSet ===========================================
"""
# Brute Force : Using List
"""
class MyHashSet:

    def __init__(self):
        self.lst = [-1] * 10 ** 7
        

    def add(self, key: int) -> None:
        self.lst[key] = key
        

    def remove(self, key: int) -> None:
        self.lst[key] = -1
        

    def contains(self, key: int) -> bool:
        if self.lst[key] != -1:
            return True
        else:
            return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)

# ---------------------------------------------------------------------------------------------------------

"""
# Optimized: Hashing + Chaining
"""

"""
# Optimized: Hashing + Chaining
"""

class ListNode:

    def __init__(self, key):
        self.val = key
        self.next = None


class MyHashSet:

    def __init__(self):
        """
        * We are creating a dummy node for each position in the list
        * We use 10 ** 4, because question states at most we will have 10 ** 4 insertions
        """
        self.lst = [ListNode(-1) for _ in range(10 ** 4)]
        

    def add(self, key: int) -> None:
        """
        * Add a node at the last postion or last node
        * if there is a node with value, we dont have to re-add as this is a hash set
        """
        # get the position as to where to add -> Hashing will give the position to us
        pos = key % len(self.lst)

        # add the node at that pos
        node = self.lst[pos] # this will give the head node - a dummy start node

        while node.next:
            # check if the key exist while looping
            if node.next.val == key:
                return
            
            node = node.next
        
        node.next = ListNode(key)
        

    def remove(self, key: int) -> None:
        # get the position as to where to add -> Hashing will give the position to us
        pos = key % len(self.lst)

        # Get the head to start iterating
        node = self.lst[pos] # this will give the head node - a dummy start node

        while node.next:
            # check if the key exist while looping
            if node.next.val == key:
                # Change the pointers
                nxtNode = node.next # get the next node
                node.next = None # remove pointer with the node
                node.next = nxtNode.next # attach the next but next node to node
                nxtNode.next = None # detach the next node
                return
            
            # move the pointer
            node = node.next

        

    def contains(self, key: int) -> bool:
        # get the position as to where to add -> Hashing will give the position to us
        pos = key % len(self.lst)

        # Get the head to start iterating
        node = self.lst[pos] # this will give the head node - a dummy start node

        while node.next:
            # check if the key exist while looping
            if node.next.val == key:
                return True
            
            # move the pointer
            node = node.next
        
        # if there is no such node
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)


# 10 =========================================== 706. Design HashMap ===========================================
class MyHashMap:

    def __init__(self):
        self.lst = [-1] * (10 ** 7)

    def put(self, key: int, value: int) -> None:
        self.lst[key] = value


    def get(self, key: int) -> int:
        if self.lst[key] != -1:
            return self.lst[key]
        else:
            return -1
        

    def remove(self, key: int) -> None:
        self.lst[key] = -1
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)

# ---------------------------------------------------------------------------------------------------------

"""
# Optimized: Hashing + Chaining
"""


class ListNode:

    def __init__(self, key, value):
        self.key = key
        self.val = value
        self.next = None

class MyHashMap:

    def __init__(self):
        """
        * We are creating a dummy node for each position in the list
        * We use 10 ** 4, because question states at most we will have 10 ** 4 insertions
        """
        self.lst = [ListNode(-1, -1) for _ in range(10**5)]
        

    def put(self, key: int, value: int) -> None:
        # get the position as to where to add -> Hashing will give the position to us
        pos = key % len(self.lst)

        # getting the fist node at that pos -> this will be the dummy node we created
        node = self.lst[pos]

        while node.next:
            if node.next.key == key:
                # update te val if key exist
                node.next.val = value
                return
            
            node = node.next
        
        # We know for sure that the key does not exist in our list -> so we add this at the end
        node.next = ListNode(key, value)
        

    def get(self, key: int) -> int:
        # get the position as to where to add -> Hashing will give the position to us
        pos = key % len(self.lst)

        # getting the fist node at that pos -> this will be the dummy node we created
        node = self.lst[pos]

        while node.next:
            if node.next.key == key:
                # returns the value to which the specified key is mapped to.
                return node.next.val
            
            node = node.next
        
        # The map contains no mapping for the key.
        return -1
        

    def remove(self, key: int) -> None:
        # get the position as to where to add -> Hashing will give the position to us
        pos = key % len(self.lst)

        # getting the fist node at that pos -> this will be the dummy node we created
        node = self.lst[pos]

        while node.next:
            if node.next.key == key:
                # removes the key and its corresponding value -> change the pointers
                nxtNode = node.next
                node.next = None
                node.next = nxtNode.next
                nxtNode.next = None

                return
            
            node = node.next
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)