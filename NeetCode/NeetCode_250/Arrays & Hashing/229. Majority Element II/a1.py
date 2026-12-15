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