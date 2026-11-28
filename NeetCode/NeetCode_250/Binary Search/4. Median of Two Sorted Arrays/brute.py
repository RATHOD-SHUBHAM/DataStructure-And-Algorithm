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