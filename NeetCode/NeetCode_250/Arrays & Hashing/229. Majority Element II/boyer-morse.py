
"""
For an array of length n:

There can be at most one majority element which is more than ⌊n/2⌋ times.
There can be at most two majority elements which are more than ⌊n/3⌋ times.
There can be at most three majority elements which are more than ⌊n/4⌋ times.

So, There can be at most k-1 majority elements which are more than ⌊n/k⌋ times.
"""

# ---------------------------------------: Boyer-Moore Logic :------------------------------------------------------------

class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        
        # !. Voting
        candidate_1 = 0
        vote_1 = 0

        candidate_2 = 0
        vote_2 = 0

        for num in nums:
            if vote_1 == 0 and num != candidate_2:
                candidate_1 = num
                
            
            elif vote_2 == 0 and num != candidate_1:
                candidate_2 = num
                
            
            if candidate_1 == num:
                vote_1 += 1
            
            elif candidate_2 == num:
                vote_2 += 1
            
            else:
                vote_1 -= 1
                vote_2 -= 1

            # this will prevent duplicate ip values from breaking the system eg: [0.0.0]
            if vote_1 < 0:
                vote_1 = 0
            if vote_2 < 0:
                vote_2 = 0

        
        # 2. Verification
        

        # This wont work when both candidate 1 and 2 are same
        # maj_1 = nums.count(candidate_1)
        # maj_2 = nums.count(candidate_2)

        maj_1 = maj_2 = 0
        for num in nums:
            if num == candidate_1:
                maj_1 += 1
            
            elif num == candidate_2:
                maj_2 += 1
        
        op = [] 
        n = len(nums)

        if maj_1 > n/3:
            op.append(candidate_1)
        
        if maj_2 > n/3:
            op.append(candidate_2)
        
        return op