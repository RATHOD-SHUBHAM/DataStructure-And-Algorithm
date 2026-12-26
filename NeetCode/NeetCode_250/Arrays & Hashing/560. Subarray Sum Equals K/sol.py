# Tc: O(n^3) | Sc: O(1)
# this will give idea of how sliding window and prefix sum could help
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)

        count = 0

        for i in range(n):
            cur_sum = 0
            for j in range(i, n):
                cur_sum += nums[j]

                if cur_sum > k:
                    break
                
                if cur_sum == k:
                    count += 1
                    break
            
        return count


# -------------------------- Prefix + Hashmap --------------------------

# Tc and Sc: O(n)

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)

        # Prefix sum
        prefix_sum = [0] * n
        prefix_sum[0] = nums[0]

        for i in range(1, n):
            prefix_sum[i] = prefix_sum[i-1] + nums[i]
        
        # Hashmap + Two sum
        dic = {0 :  1} # Sum of subarray : No of occurance of subarray with this sum

        count = 0
        
        for i in range(n):
            diff = prefix_sum[i] - k # Check if this is a subarray with sum k

            # If diff was seen at index j, then the subarray from j+1 to i has sum = k.
            if diff in dic:
                count += dic[diff] # Include all the subarray
            
            if prefix_sum[i] in dic:
                dic[prefix_sum[i]] += 1
            else:
                dic[prefix_sum[i]] = 1
        
        return count

# -------------------------- Prefix + Hashmap Single Pass--------------------------

# this will give idea of how sliding window and prefix sum could help
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)

        history = {0 : 1} # how many subarray had this given sum
        
        total = 0 # calculte the running sum

        count_subarry_sum = 0

        for num in nums:
            total += num
            diff = total - k # chop of the section to get a subarry with sum = k

            if diff in history:
                # we found a place from where we can create a subarray with sum = k
                count_subarry_sum += history[diff]
            
            if total in history:
                histroy[total] += 1 # we found another subarray with this total sum
            else:
                history[total] = 1
        
        return count_subarry_sum
            
