"""
Misra-Gries generalization of Boyer-Moore.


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