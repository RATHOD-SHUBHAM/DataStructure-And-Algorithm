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