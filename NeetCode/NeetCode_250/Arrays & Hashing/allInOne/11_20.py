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


# 13.1 =========================================== 303. Range Sum Query - Immutable ===========================================
# Tc: O(n) | Sc: O(1)

# Using For Loop
class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = nums
        

    def sumRange(self, left: int, right: int) -> int:
        
        sum_of_ele = 0

        for i in range(left, right + 1):
            sum_of_ele += self.nums[i]
        
        return sum_of_ele


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)


# ---------------------------------- ------------------ ------------------- ------------------ -
# Tc: O(1) | Sc: O(1)
# The pre-computation done in the constructor takes O(n) time. Each sumRange query's time complexity is O(1) as the look up operation is constant time.

# Using PreFix Sum
class NumArray:

    def __init__(self, nums: list[int]):
        self.nums = nums

        n = len(self.nums)

        self.prefix_sum = [-1] * n
        self.prefix_sum[0] = self.nums[0]

        # compute the prefix sum for the array
        for i in range(1, n):
            self.prefix_sum[i] = self.prefix_sum[i-1] + self.nums[i]

    def sumRange(self, left: int, right: int) -> int:
        # if right has the total length, and we exclude the left -1 part, we get the sum between left and right
        if left - 1 >= 0:
            return self.prefix_sum[right] - self.prefix_sum[left - 1]
        else:
            return self.prefix_sum[right]
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)


# 13.2 =========================================== 304. Range Sum Query 2D - Immutable ===========================================
class NumMatrix:

    def __init__(self, matrix: list[list[int]]):
        self.matrix = matrix

        m = len(self.matrix) # no of rows
        n = len(self.matrix[0]) # no of columns

        # Compute the prefix sum
        self.mat = [[math.inf for _ in range(n)]for _ in range(m)]
        self.mat[0][0] = self.matrix[0][0]

        # compute the prefix sum for first row
        for j in range(1, n):
            self.mat[0][j] = self.mat[0][j-1] + self.matrix[0][j]
        
        # compute the prefix sum of first column
        for i in range(1, m):
            self.mat[i][0] = self.mat[i-1][0] + self.matrix[i][0]
        
        # Compute the prefix sum for middle section of matrix
        for i in range(1, m):
            for j in range(1, n):
                self.mat[i][j] = self.matrix[i][j] + self.mat[i-1][j] + self.mat[i][j-1] - self.mat[i-1][j-1]
        
        # print(self.mat)

        
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # Sum of the whole block
        total_block_sum = self.mat[row2][col2]

        # left portion of the block
        left_portion = self.mat[row2][col1 - 1] if col1 - 1 >= 0 else 0

        # upper poertion of the block
        upper_portion = self.mat[row1-1][col2] if row1 - 1 >= 0 else 0

        # common area : add this back because we ended up removing twice
        diagonal_area = self.mat[row1-1][col1-1] if row1 - 1 >= 0 and col1 - 1 >= 0 else 0

        # Apply formula
        sum_of_section_of_block = total_block_sum - (left_portion + upper_portion) + diagonal_area

        return sum_of_section_of_block



# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)
