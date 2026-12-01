# 1. ============================================  704. Binary Search ============================================================================
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        
        left = 0
        right = n - 1
        
        while left <= right:
            mid = left + (right - left) // 2
            # print(mid)
            
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        
        return -1

# ============================================ Bisect Left ============================================================================
class Solution:
    def search(self, nums: list[int], target: int) -> int:

        idx = bisect.bisect_left(nums, target)

        # bounds guard
        if idx >= len(nums):
            return -1

        if nums[idx] == target: # nums[i] >= t
            return idx
        else:
            return -1

# ============================================ Bisect Right ============================================================================
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        idx = bisect.bisect_right(nums, target)

        # bounds guard
        if idx - 1 < 0:
            return -1

        if nums[idx-1] == target: # nums[i] > t
            return idx - 1
        else:
            return -1

# 2. ============================================ 35. Search Insert Position ============================================================================
class Solution:
    def bisect_left(self, nums, target):
        left = 0
        right = len(nums)

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid
            
        return left
    
    def bisect_right(self, nums, target):
        left = 0
        right = len(nums)

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] <= target:
                left = mid + 1
            else:
                right = mid
            
        return left

    def searchInsert(self, nums: list[int], target: int) -> int:
        idx_left = self.bisect_left(nums, target)
        print(idx_left)

        idx_right = self.bisect_right(nums, target)
        print(idx_right)

        return idx_left # or idx_right


# 2.1. ============================================ 34. Find First and Last Position of Element in Sorted Array ============================================================================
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

# ============================================ Lc: 34, 35: Combine 1 adn 2 ============================================================================
def bisect_left(nums, target):
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid          # keep mid as a candidate
    return left


def bisect_right(nums, target):
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] <= target:  # the only change: < becomes <=
            left = mid + 1
        else:
            right = mid
    return left


# LeetCode 35: works with or without duplicates
def searchInsert(nums, target):
    return bisect_left(nums, target)


# LeetCode 34: first and last occurrence
def searchRange(nums, target):
    first = bisect_left(nums, target)
    last = bisect_right(nums, target) - 1
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    return [first, last]


# 3. ============================================ 374. Guess Number Higher or Lower ============================================================================
class Solution:
    def guessNumber(self, n: int) -> int:
        left = 1
        right = n

        while left <= right:
            mid = left + (right - left) // 2

            pick = guess(mid) # call the api

            if pick == -1:
                right = mid - 1
            elif pick == 1:
                left = mid + 1
            else:
                return mid


# 4. ============================================ 69. Sqrt(x) ============================================================================
# https://leetcode.com/problems/sqrtx/solutions/8617044/brute-force-binary-search-2-approach-opt-emxb

# ===================================== Brute Force =====================================
# The square root of x is the number that, multiplied by itself, gives x.
# k * k = x, in our case we have to round it down so k * k <= x
# O(√x) time. 

class Solution:
    def mySqrt(self, x: int) -> int:
        k = 0
        # Check if k hold number that works for k * k <= x
        while (k+1) * (k+1) <= x:
            k += 1
        
        return k


# ================= Same as above but with a for loop instead of while loop

class Solution:
    def mySqrt(self, x: int) -> int:
        ans = 1

        for i in range(1, x+1):
            if i * i <= x:
                ans = i
            else:
                return ans


# Time: O(log x), about 31 iterations at most.
# Space: O(1).
# ===================================== k * k > x =====================================
# Find the first k where k*k > x

class Solution:
    def mySqrt(self, x: int) -> int:
        # Bisect right
        left = 0
        right = x + 1 # consider case where input x = 1

        while left < right:
            mid = left + (right - left) // 2

            if mid * mid <= x:
                left = mid + 1 # “mid is good, so the first bad one is after mid.”
            else:
                right = mid # mid is bad, so the first bad one is at mid or earlier.”
        
        #  Bisect right returns the first index where the value is strictly greater than the target, and the last valid element is one position before that
        return left - 1


# ========================== Bisect Right II ==========================

class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x + 1

        while left <= right:
            mid = left + (right - left) // 2

            if mid * mid <= x:
                left = mid + 1
            else:
                right = mid - 1
        
        return left - 1

# ========================== Bisect Right III ==========================

class Solution:
    def mySqrt(self, x: int) -> int:
        if x <= 1 :
            return x

        left = 1
        right = x

        while left < right:
            mid = left + (right - left) // 2

            if mid * mid <= x:
                left = mid + 1
            else:
                right = mid
        
        return left - 1


# ===================================== k * k <= x =====================================
# Find the last good k, where k * <= x
class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x

        ans = 0 # keep track of the answer

        while left <= right:
            mid = left + (right - left) // 2

            if mid * mid <= x:
                ans = mid # This can be a potential answer

                left = mid + 1
            else:
                right = mid - 1
            
        return ans

# ===================================== Optional Speedup =====================================
# Optional speedup: for x >= 2, the root is at most x // 2, so you can start with right = x // 2. It’s a constant-factor gain and not required.
# Find the last good k, where k * <= x
class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x if x <=1 else x // 2

        ans = 0 # keep track of the answer

        while left <= right:
            mid = left + (right - left) // 2

            if mid * mid <= x:
                ans = mid # This can be a potential answer

                left = mid + 1
            else:
                right = mid - 1
            
        return ans


# ===================================== Newton’s method =====================================
# Good to know - not necessarily to remember for interview
"""
# The idea

Say you have a guess r that is too big (r * r > x). Then x // r is too small.

Why: r * (x / r) = x. If r is bigger than the true root, the other factor x / r has to be smaller than the true root. The two factors multiply to x, so one sits above the root and one sits below.

So the real root is trapped between x // r and r. Averaging them gives a better guess:
    new r = (r + x // r) // 2
Repeat until the guess is no longer too big (r * r <= x).

"""

class Solution:
    def mySqrt(self, x: int) -> int:
        r = x

        while r * r > x:
            r = (r + (x//r)) // 2
        
        return r


# 5. ============================================ 74. Search a 2D Matrix ============================================================================
class Solution:
    def findTarget(self, arr, n, target):
        left = 0
        right = n - 1

        while left <= right: 
            mid = left + (right - left) // 2

            if arr[mid] == target:
                return True
            elif arr[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        
        return False
        
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        for i in range(m):
            if self.findTarget(matrix[i], n, target) == True:
                return True
        
        return False

# =============================================== Search 2D Matrix  ===============================================

# Tc: O(log(m*n)) | Sc: O(1)
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        # Flatten the index
        left = 0
        right = (m*n) - 1

        while left <= right:
            mid = left + (right - left) // 2

            # Bring index back to 2D Space
            r = mid // n
            c = mid % n

            val = matrix[r][c]

            if val == target:
                return True
            elif val < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return False

# 6. ============================================ 875. Koko Eating Bananas ============================================================================
# Tc: O(nlogm) | Sc: O(1)

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        n = len(piles)

        max_val = max(piles)

        left = 1
        right = max_val

        while left < right:
            mid = left + (right - left) // 2 # Rate at which koko will eat banana

            total_time_taken = 0
            for i in range(n):
                time_taken = math.ceil(piles[i] / mid)
                total_time_taken += time_taken


            if total_time_taken <= h:
                # Koko can comfortably finish in given time with this rate, so try to further lower the speed and check
                right = mid
            else:
                left = mid + 1 # increase the rate at which koko eats, so she can finish on time
        
        return left # or right

# 7. ============================================ 1011. Capacity To Ship Packages Within D Days ============================================================================
# Find the smallest capacity of ship such that all packages can be shipped within d days

class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left = max(weights) # the ship has to be able to carry the heaviest single package, otherwise that package could never be shipped.
        right = sum(weights) # load all the package in one day, so ship weight should be sum of all weights

        while left < right:
            # pick a capacity to test if this can be taken in d days
            mid = left + (right - left) // 2 # weight of ship

            # Calculate how many days will it take with current weight of the ship
            no_of_days = 1 # Because the first day is already in progress before you load anything
            load = 0
            for w in weights:
                # If the load exceeds the ship weight, load it the next day
                if load + w > mid:
                    no_of_days += 1
                    load = w
                
                else:
                    load += w
            
            # Adjust the capacity
            if no_of_days <= days:
                # If the weight of ship is high such that we are taking less days than given days, we can try reducing the load of ship
                right = mid
            else:
                left = mid + 1
        
        return left

# 8. ============================================ 153. Find Minimum in Rotated Sorted Array ============================================================================
# The array is sorted, and has unique numbers
# so if we take the middle ele and check to the right, we will know that:
    # In actual sorted array , the mid has to be less than right.
    # if mid is greater than right, then we know array was rotated and smallest element are on right side 
    # if mid is smaller than right, we know that smallest element is possibly on left

class Solution:
    def findMin(self, nums: list[int]) -> int:
        n = len(nums)

        left = 0
        right = n - 1

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] > nums[right]:
                # search space is on the right
                left = mid + 1
            elif nums[mid] < nums[right]:
                # # search space is on the left
                right = mid
        
        return nums[left]


# 9. ============================================ 33. Search in Rotated Sorted Array ============================================================================
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)

        left = 0
        right = n - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid
            

            elif nums[mid] > nums[right]:
                # Left half is sorted
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            
            # elif nums[mid] <= nums[right]:
            else:
                # Right half is sorted
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
            
        return -1



# 10. ============================================ 81. Search in Rotated Sorted Array II ============================================================================
class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        n = len(nums)

        left = 0
        right = n - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return True
            

            elif nums[mid] > nums[right]:
                # Left half is sorted
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            
            elif nums[mid] < nums[right]:
                # Right half is sorted
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
            
            else:
                # nums[mid] == nums[right]: can't tell which half is sorted, so reduce the right
                right = right - 1
            
        return False



# ========================== Trim Duplicates ==========================

class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        n = len(nums)

        left = 0
        right = n - 1

        while left <= right:

            # Skip Duplicates
            while left < right and nums[left] == nums[left + 1]:
                left += 1
            
            while left < right and nums[right] == nums[right - 1]:
                right -= 1


            # Search in distinct sorted array
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return True
            

            elif nums[mid] > nums[right]:
                # Left half is sorted
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            
            # elif nums[mid] < nums[right]:
            else:
                # Right half is sorted
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

            
        return False


# 11. ============================================ 981. Time Based Key-Value Store ============================================

class TimeMap:

    def __init__(self):
        self.dict = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.dict:
            self.dict[key] = ([], [])

        val, tme = self.dict[key]
        val.append(value)
        tme.append(timestamp)
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dict:
            return ""
        
        val, tme = self.dict[key]

        idx = bisect.bisect_right(tme, timestamp)
        # if we do bisect left then there is a hidden issue that comes up of how do we return
        # bisect left = nums[i] >= t
        # so if we found the target we return i,
        # if target is not there, ie nums[i] > t, then we have to return i - 1
        # but how do we understand when to return i or i-1
        # but with bisect right , we can always return i - 1

        return val[idx - 1] if idx - 1 >= 0 else ""

# -----------------------------------------------------------------------------------------------

class TimeMap:
    def __init__(self):
        self.store = {}                      # key -> (timestamps, values)

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            # if key is not there, then create empty list to insert the key {val, timestamp} in the dic
            self.store[key] = ([], [])     # dict now holds: key -> (empty times list, empty vals list)
        
        # grab the list if already existing
        times, vals = self.store[key]      # times and vals point at THOSE SAME lists
        times.append(timestamp)            # changes the list inside the dict
        vals.append(value)                 # changes the list inside the dict

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        
        
        times, vals = self.store[key]

        left = 0 
        right = len(times)

        while left < right:
            mid = (left + right) // 2

            if times[mid] <= timestamp:
                left = mid + 1               # mid is allowed, look right
            else:
                right = mid                  # mid is too new, keep as boundary
        
        # left = first index with time > timestamp
        return vals[left - 1] if left > 0 else ""

# 12. ============================================ 410. Split Array Largest Sum ============================================================================
class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        left = max(nums)
        right = sum(nums)

        ans = sum(nums) # if there is only 1 split then our largest sum is sum of all elements

        while left < right:
            # pick a sum for the split and test if this is the minimized split
            # assumption: this is the minimized split
            mid = left + (right - left) // 2

            # greedily check if the assumed split can satisfy the k split condition
            split = 1 # the first split is already in progress
            cur_sum = 0

            for num in nums:
                if cur_sum + num > mid:
                    cur_sum = num
                    split += 1
                else:
                    cur_sum += num
            

            # Now check if the split is satisfied and then adjust the assumed minimized split
            if split > k:
                # then we need to increase the assumed minimized sum
                left = mid + 1
            else:
                ans = mid
                right = mid
        
        return ans


# ========================================= Without using an extra variable to store the answer =========================================


class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        left = max(nums)
        right = sum(nums)

        while left < right:
            # pick a sum for the split and test if this is the minimized split
            # assumption: this is the minimized split
            mid = left + (right - left) // 2

            # greedily check if the assumed split can satisfy the k split condition
            split = 1 # the first split is already in progress
            cur_sum = 0

            for num in nums:
                if cur_sum + num > mid:
                    cur_sum = num
                    split += 1
                else:
                    cur_sum += num
            

            # Now check if the split is satisfied and then adjust the assumed minimized split
            if split > k:
                # then we need to increase the assumed minimized sum
                left = mid + 1
            else:
                right = mid
        
        return right


# 13. ============================================ 4. Median of Two Sorted Arrays ============================================================================
# ============================================ Merge Logic ============================================s
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        m = len(nums1)
        n = len(nums2)

        total_len = (m + n) 

        result = []

        # Merge logic from merge sort
        p1 = 0
        p2 = 0

        # Merge Logic
        while p1 < m and p2 < n:
            if nums1[p1] < nums2[p2]:
                result.append(nums1[p1])
                p1 += 1
            
            else:
                result.append(nums2[p2])
                p2 += 1
        
        # if elements are remaining from some array : the leftovers
        while p1 < m:
            result.append(nums1[p1])
            p1 += 1

        
        while p2 < n:
            result.append(nums2[p2])
            p2 += 1


        # Now check if this is odd or even merged array: formula changes are per that
        if total_len % 2 == 0:
            # median = (x + y) / 2
            idx1 = (total_len - 1) // 2
            idx2 = idx1 + 1

            val1 = result[idx1]
            val2 = result[idx2]

            return (val1 + val2) / 2
        
        else:
            # discard idx2
            idx1 = total_len // 2
            val1 = result[idx1]

            return val1

class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        m = len(nums1)
        n = len(nums2)

        total_len = (m + n) 

        result = []

        # Merge logic from merge sort
        p1 = 0
        p2 = 0

        # Merge Logic
        while p1 < m and p2 < n:
            if nums1[p1] < nums2[p2]:
                result.append(nums1[p1])
                p1 += 1
            
            else:
                result.append(nums2[p2])
                p2 += 1
        
        # if elements are remaining from some array : the leftovers
        while p1 < m:
            result.append(nums1[p1])
            p1 += 1

        
        while p2 < n:
            result.append(nums2[p2])
            p2 += 1


        # Now check if this is odd or even merged array: formula changes are per that
        if total_len % 2 == 0:
            # median = (x + y) / 2
            idx1 = (total_len - 1) // 2
            idx2 = idx1 + 1

            val1 = result[idx1]
            val2 = result[idx2]

            return (val1 + val2) / 2
        
        else:
            # discard idx2
            idx1 = total_len // 2
            val1 = result[idx1]

            return val1



# ======================================== Seperate Func  ================================================

class Solution:
    def merge(self, nums1, nums2):

        m = len(nums1)
        n = len(nums2)

        i = j = 0

        result = []

        while i < m and j < n:
            if nums1[i] < nums2[j]:
                result.append(nums1[i])
                i += 1
            else:
                result.append(nums2[j])
                j += 1
        
        while i < m:
            result.append(nums1[i])
            i += 1
        
        while j < n:
            result.append(nums2[j])
            j += 1
            
        
        return result

    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:

        result = self.merge(nums1, nums2)

        idx1 = (len(result) - 1) // 2
        idx2 = idx1 + 1

        if len(result) % 2 == 0:
            return (result[idx1] + result[idx2]) / 2
        else:
            return result[idx1]


# =========================================== Count Logic ============================================
"""

Count first (count += 1 BEFORE the check)

The first element gets count = 1, so you are counting like a person: 1st, 2nd, 3rd.
Use +1: idx1 = (m + n + 1) // 2

Count after (count += 1 AFTER the check)

The first element gets count = 0, so you are counting like an array index: 0, 1, 2.
Use -1: idx1 = ((m + n) - 1) // 2

Rule to remember:

Counter starts at 1 (increment first), so use +1.
Counter starts at 0 (increment last), so use -1.

Why: the same element is at position 3 when counting from 1, and at index 2 when counting from 0. The +1 and -1 formulas differ by exactly that 1.

Don't forget: write ((m + n) - 1) // 2, not (m + n) - 1 // 2. The // runs first, so the second one gives the wrong number.


"""




# =================================== Count Frist ===================================


class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        m = len(nums1)
        n = len(nums2)

        total_len = (m + n)


        # Merge logic but without addition array and just counting
        p1 = 0
        p2 = 0

        count = 0 # keep track of which index we are currently at

        # Our desired index that is needed
        # add +1 because assume we have 11 element: we need our split at 6, or else we will be making a split at 5.
        # that will have 5 eleon  left and 6 on righ, we want it other way round right, hence +1
        idx1 = (m + n + 1) // 2
        idx2 = idx1 + 1

        # Value from that desired index
        val1 = -math.inf
        val2 = -math.inf

        # Merge Logic
        while p1 < m and p2 < n:
            if nums1[p1] < nums2[p2]:
                count += 1
                
                # Check if we are the desired index
                if count == idx1:
                    val1 = nums1[p1]
                
                elif count == idx2:
                    val2 = nums1[p1]
                
                p1 += 1
            
            else:
                count += 1
                
                # Check if we are the desired index
                if count == idx1:
                    val1 = nums2[p2]
                
                elif count == idx2:
                    val2 = nums2[p2]
                
                p2 += 1
        
        # if elements are remaining from some array : the leftovers
        while p1 < m:

            count += 1
            
            if count == idx1:
                val1 = nums1[p1]
            
            elif count == idx2:
                val2 = nums1[p1]
            
            p1 += 1

        
        while p2 < n:
            count += 1
                
            if count == idx1:
                val1 = nums2[p2]
            
            elif count == idx2:
                val2 = nums2[p2]
            
            p2 += 1



        # Now check if this is odd or even merged array: formula changes are per that
        if total_len % 2 == 0:
            # median = (x + y) / 2
            # take both the index
            return (val1 + val2) / 2
        
        else:
            # discard idx2
            return val1


# =================================== Count After ===================================
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        m = len(nums1)
        n = len(nums2)

        total_len = (m + n)


        # Merge logic but without addition array and just counting
        p1 = 0
        p2 = 0

        count = 0 # keep track of which index we are currently at

        # Our desired index that is needed
        idx1 = ((m + n) - 1) // 2 # grouping of operator matters
        idx2 = idx1 + 1

        # Value from that desired index
        val1 = -math.inf
        val2 = -math.inf

        # Merge Logic
        while p1 < m and p2 < n:
            if nums1[p1] < nums2[p2]:
                
                # Check if we are the desired index
                if count == idx1:
                    val1 = nums1[p1]
                
                elif count == idx2:
                    val2 = nums1[p1]
                
                count += 1
                p1 += 1
            
            else:
                
                # Check if we are the desired index
                if count == idx1:
                    val1 = nums2[p2]
                
                elif count == idx2:
                    val2 = nums2[p2]
                
                count += 1
                p2 += 1
        
        # if elements are remaining from some array : the leftovers
        while p1 < m:
            
            if count == idx1:
                val1 = nums1[p1]
            
            elif count == idx2:
                val2 = nums1[p1]
            
            count += 1
            p1 += 1

        
        while p2 < n:
                
            if count == idx1:
                val1 = nums2[p2]
            
            elif count == idx2:
                val2 = nums2[p2]
            
            count += 1
            p2 += 1



        # Now check if this is odd or even merged array: formula changes are per that
        if total_len % 2 == 0:
            # median = (x + y) / 2
            # take both the index
            return (val1 + val2) / 2
        
        else:
            # discard idx2
            return val1


# =================================== Binary Search ===================================
class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # always search the SHORTER array
        m = len(nums1)
        n = len(nums2)

        # if my nums1 > nums 2, assume half = 5 elements we need in total, when i take certail element from from nums1(len of nums 1 is 6), which is c, then our d,which is remainging element from nums2(nums2 len is 3) will be d = 5 - c, now c is small like 0, then we need 5 elements from num2, what if nums2 if small and has only 3 element, then we are short of 2 element
        # if we swap , we are ensure that it doesnot happen , now nums1 has 3 elemnt and d = 5 - 0, since nums2 is bigger than nums1, we know we have 5 elements that we can easily take
        if m > n:
            return self.findMedianSortedArrays(nums2, nums1)
        

        # Number of elements that form the left half: this is len and not index
        half = (m + n + 1) // 2          # size of the left side

        left = 0 
        right = m               
        
        while left <= right:
            c = left + (right-left) // 2      # c = how many elements to take from nums1
            d = half - c                 # from nums2 (forced)

            # the four numbers touching the cuts (sentinels when a side is empty)
            l1 = nums1[c - 1] if c > 0 else float('-inf')
            r1 = nums1[c]     if c < m else float('inf')
            l2 = nums2[d - 1] if d > 0 else float('-inf')
            r2 = nums2[d]     if d < n else float('inf')

            if l1 <= r2 and l2 <= r1:    # valid split
                if (m + n) % 2:
                    return float(max(l1, l2))
                return (max(l1, l2) + min(r1, r2)) / 2
            
            elif l1 > r2:
                right = c - 1            # took too many from nums1
            
            else:
                # l2 > r1
                left = c + 1             # took too few from nums1


# 14. ============================================ 1095. Find in Mountain Array ============================================================================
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
        
        

