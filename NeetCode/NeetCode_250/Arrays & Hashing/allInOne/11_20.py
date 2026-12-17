# 11 =========================================== 347. Top K Frequent Elements ===========================================
# This can also be solved with Quick Select Algorithm.

# Using idea from : 11. Frequency Sort algorithm
# Tc and Sc: O(n)
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)

        # 1. Get Frequencey
        dic = collections.defaultdict(int)
        for num in nums:
            dic[num] += 1
        
        # 2. Organize frequency in their respective buckets
        freq_bucket = [[] for _ in range (n + 1)]
        for key, val in dic.items():
            freq_bucket[val].append(key)

        # 3. Extract most frequent from the bucket
        op = []
        for ele in reversed(freq_bucket):
            if ele:
                op.extend(ele)
            
            if len(op) == k:
                return op




"""
Time & Space Complexity Analysis
-----------

Time Complexity: O(n)

Let's break it down step by step:
* Building count → Counter(nums) iterates through all elements → O(n)
* Building freq_bucket → iterates over unique elements in count → O(n) (at most n unique elements)
* Extracting elements → in the worst case, iterates through all buckets and elements → O(n)

    | Overall: O(n) + O(n) + O(n) = O(n)

This is why bucket sort is preferred here over a heap-based approach (which would be O(n log k)).

-----------

Space Complexity: O(n)

* count dictionary → stores at most n unique elements → O(n)
* freq_bucket → array of size n+1, total elements across all buckets = number of unique elements → O(n)
* output → stores k elements → O(k)

    | Overall: O(n)

-----------

Quick Insight 💡

The key tradeoff here is:

Approach	Time	Space
Bucket Sort O(n)	O(n)    # Current solution
Heap-based	O(n log k)	O(n)

Current approach is optimal for this problem.
"""


# 12 =========================================== 271. Encode and Decode Strings ===========================================
# Generalized solution: Length Prefix Encoding
# Tc: O(n) | Sc: O(n)

class Codec:
    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string.
        """
        s = ""
        for st in strs:
            len_of_st = len(st)
            s += str(len_of_st) + "#" + st

        return s

    def decode(self, s: str) -> List[str]:
        """Decodes a single string to a list of strings.
        """
        n = len(s)
        j = 0
        op = []

        while j < n:
            i = j
            while s[i] != "#":
                i += 1
            
            len_of_st = int(s[j : i])
            st = s[i+1 : len_of_st + i + 1]
            op.append(st)

            j = len_of_st + i + 1
        
        return op
        


# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(strs))
