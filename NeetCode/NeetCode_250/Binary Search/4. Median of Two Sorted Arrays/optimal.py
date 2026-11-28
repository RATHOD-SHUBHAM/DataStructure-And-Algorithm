class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # always search the SHORTER array
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        half = (m + n + 1) // 2          # size of the left side

        left, right = 0, m               # c = how many elements to take from nums1
        while left <= right:
            c = (left + right) // 2      # from nums1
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
                left = c + 1             # took too few from nums1