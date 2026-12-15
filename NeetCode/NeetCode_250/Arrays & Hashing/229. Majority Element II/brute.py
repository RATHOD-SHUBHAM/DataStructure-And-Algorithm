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

    


