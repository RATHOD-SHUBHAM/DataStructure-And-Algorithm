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