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


# 14 =========================================== 238. Product of Array Except Self ===========================================
# Formula: Product of all element on left * Product of all element on right

# Using 2 array for - running prod
# Tc & Sc: O(n) | O(n)
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        # Left Running Sum
        left_prod = [1] * n
        for i in range(1, n):
            left_prod[i] = left_prod[i - 1] * nums[i-1]
        
        # Right Running Sum
        right_prod = [1] * n
        for i in reversed(range(n-1)):
            right_prod[i] = right_prod[i+1] * nums[i+1]

        op = [1] * n
        for i in range(n):
            op[i] = left_prod[i] * right_prod[i]
        

        return op

# ----------- Single Array ------------------------------------ ----------------- -----------------     

# Using 1 array for - running prod
# Tc & Sc: O(n) | O(1) # The problem statement mentions that using the answer array doesn't add to the space complexity.
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        output = [1] * n
        for i in range(1, n):
            output[i] = output[i-1] * nums[i-1]
        
        right_prod = 1
        for i in reversed(range(n-1)):
            right_prod = right_prod * nums[i+1]
            output[i] = right_prod * output[i]
        
        return output
    

"""
The Key Differentiating Factor
Method 1: Uses 3 separate arrays → O(n) extra space
Method 2: Uses 1 array + 1 variable → O(1) extra space (if the output array doesn't count)

"""

# 15 =========================================== 36. Valid Sudoku ===========================================
"""
Formula to get
1. Sub Cell No : (row // sub_row_size) , (col // sub_row_col)
2. Cell No : (row * No of Col) + col

Formula of row-major-order: 
row-major-order is used to convert 2D into 1D array:
    Cell No : (row * No of Col) + col
"""

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        m = len(board)
        n = len(board[0])

        row_dict = collections.defaultdict(list)
        col_dict = collections.defaultdict(list)
        cell_dict = collections.defaultdict(list)

        for row in range(m):
            for col in range(n):
                cell_val = board[row][col]

                if cell_val == '.':
                    continue
                
                if (cell_val in row_dict[row]) or (cell_val in col_dict[col]) or (cell_val in cell_dict[row // 3, col // 3]):
                    return False
                
                row_dict[row].append(cell_val)
                col_dict[col].append(cell_val)
                cell_dict[row // 3, col // 3].append(cell_val)
        
        return True

# ------------------------------------ Using set ------------------------------------

# Tc: O(N^2) | Sc: O(N)
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_set = collections.defaultdict(set)
        col_set = collections.defaultdict(set)
        cell_set = collections.defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = board[r][c]

                if val == '.':
                    continue
                
                if (val in row_set[r]) or (val in col_set[c]) or val in cell_set[(r // 3, c // 3)]:
                    return  False
                
                row_set[r].add(val)
                col_set[c].add(val)
                cell_set[(r // 3, c // 3)].add(val)
        
        return True
    

# ------------------------------------ Using Cell No ------------------------------------


"""
Formula of row-major-order: 
row-major-order is used to convert 2D into 1D array:
    Cell No : (row * No of Col) + col
"""

# Tc: O(N^2) | Sc: O(N)

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_set = collections.defaultdict(set)
        col_set = collections.defaultdict(set)
        cell_set = collections.defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = board[r][c]

                if val == '.':
                    continue

                cell_no = (r // 3 * 3) + c // 3
                
                if (val in row_set[r]) or (val in col_set[c]) or val in cell_set[cell_no]:
                    return  False
                
                row_set[r].add(val)
                col_set[c].add(val)
                cell_set[cell_no].add(val)
        
        return True


# 16 =========================================== 128. Longest Consecutive Sequence ===========================================
# ------------------------------------------ Counting Forward ------------------------------------------
# Tc and Sc: O(N)
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)

        # Convert list to set for O(1) average-time lookups
        # Also removes duplicate values automatically
        nums_set = set(nums)

        lcs = 0

        # Iterate over the SET instead of the original list
        # to avoid processing duplicate numbers unnecessarily
        for num in nums_set:

            # Important: To prevent recounting of same sequence multiple times
            # Only start counting from the BEGINNING of a sequence
            # If (num - 1) exists, then `num` is not a sequence start → skip
            if num - 1 in nums_set:
                continue
            
            count = 1
            while num+1 in nums_set:
                count += 1
                num += 1  # move to next consecutive number
            
            # Update the global maximum if the current sequence is longer
            lcs = max(lcs, count)
        
        return lcs





# ------------------------------------------ Counting Backward ------------------------------------------
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        n = len(nums)

        nums_set = set(nums)

        max_len = 0

        for num in nums_set:
            # Important: To prevent recounting of same sequence multiple times
            if num + 1 in nums_set:
                continue

            count = 1
            while num - 1 in nums_set:
                count += 1
                num -= 1
            
            max_len = max(max_len, count)
        
        return max_len


# 17.1 =========================================== 121. Best Time to Buy and Sell Stock ===========================================

"""
Idea:
Assume the current day is min price and explore the upcoming days in hope of finding a higher price to sell at. 

"""

# Tc: O(n^2) "|" Sc: O(1)

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        profit = 0

        for i in range(n-1):
            min_price = prices[i] # assume current day price to be min
            
            # Explore to find high selling price
            for j in range(i+1, n):
                max_price = prices[j]

                cur_profit = max_price - min_price

                profit = max(profit, cur_profit)
        
        return profit

# ------------------------------------ Using 1 pass ------------------------------------

# Tc: O(n) "|" Sc: O(1)

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        min_price = math.inf

        profit = 0

        for i in range(n):
            cur_price = prices[i]

            # If cur day has lower price then -> Buy
            if cur_price < min_price:
                min_price = cur_price # Valley
            
            else:
                # Sell on this day -> check the profit
                cur_profit = cur_price - min_price # Peak
                profit = max(profit, cur_profit) # Max Peak
        
        return profit

# 17.2 =========================================== 122. Best Time to Buy and Sell Stock II ===========================================

"""
Total Profit=∑_i(height(peak_i)−height(valley_i​)

Idea: Every valley we buy stock and every peak we sell the stock
"""
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        profit = 0

        i = 0

        while i < n - 1:
            # Get the next valley
            while i < n - 1 and prices[i] >= prices[i+1]:
                i += 1
            
            valley = prices[i]

            # Get the next peak
            while i < n - 1 and prices[i] <= prices[i+1]:
                i += 1
            
            peak = prices[i]

            cur_profit = peak - valley

            profit += cur_profit

        return profit
    

# ------------------------------------ Compounding ------------------------------------

"""
Total Profit=∑_i(height(peak_i)−height(valley_i​)

Idea: Every inclination is a profit

Take ex :- [1,4,7,8]
if you take (1, 8) , diff = 7
or if you take (1, 4), (4, 7), (7, 8), diff = 3 + 3 + 1 = 7

Going directly to 8, or going to 8 by adding all differences in between is same in result, so rather than thinking to jump, think it in this way.
"""
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)

        profit = 0

        buy = prices[0]

        for i in range(1, n):
            # if prices[i] < prices[i-1]:
            #     buy = prices[i] # saying we got to buy here
            # else:
            #     sell
            #     profit += prices[i] - prices[i-1]

            # Simplifying the abiove by keeping only sell.
            if prices[i] >= prices[i-1]:
                profit += prices[i] - prices[i-1]
        
        return profit



# 18 =========================================== 229. Majority Element II ===========================================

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


# 19 =========================================== 560. Subarray Sum Equals K ===========================================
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


# 20 =========================================== 41. First Missing Positive ===========================================

# Note that positive integers are greater than zero.

'''
For an array of length n, if the array does not contain all of the integers in the range 1 to n+1, the smallest missing positive integer is the first integer missing from that range.

eg: range [1, n+1]
[1,2,3] -> range [1,4] > missing 4
[2,3,4] -> range [1,4] > missing 1
[7,8,9,11,12] -> range [1,6] > missing 1
'''

# Tc and Sc :O(n)
class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)

        max_range = n+1 # Elements will always be in range [1, n], in an array of size n.

        num_set = set(nums) # O(n)

        for x in range(1, max_range):
            if x not in num_set:
                return x
        
        # --- Fallback ---
        # All numbers 1..n are present, so the answer is n+1.
        return n + 1  # all 1..n present, answer is n+1
            
# If a value is not at its corresponding index, then that is the missing element


# ------------------------- Visited Marking Approach -------------------------

# Tc: O(n) Sc :O(1)

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)

        # Step 1: replace negatives with 0
        for i in range(n):
            if nums[i] < 0:
                nums[i] = 0

        # Step 2: mark visited indices
        for i in range(n):
            val = abs(nums[i])
            idx = val - 1 # map value → index (1→0, 2→1, 3→2, ...)

            if idx < 0 or idx >= n: 
                continue

            if nums[idx] > 0:
                nums[idx] *= -1 # mark visited: flip to negative

            elif nums[idx] == 0:
                nums[idx] = -(n + 1) # Ideal Value: special sentinel for zero slots:
                                    # negative (= visited) but abs() gives n+1, which is out of bounds and safely
                                    # ignored in this loop if seen again
            
            # else:
                # if there is a negative val, then its already visited

        # Step 3: find first unvisited index
        for x in range(n):
            val = nums[x]
            if val >= 0:  # 0 or positive = not visited
                return x + 1

        # --- Step 4: Fallback ---
        # All numbers 1..n are present, so the answer is n+1.
        return n + 1  # all 1..n present, answer is n+1
    
# ------------------------- Cycle Sort Approach -------------------------

# Cycle sort in range
# Remeber array looks like : 
# Index: [0, 1, 2.....n-1]
# Array: [1, 2, 3.... n]
class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)

        i = 0

        # Step 1: Cycle sort to place element in correct position
        while i < n:
            # Keep looping until we find an element that is at its correct position.
            correct_idx = nums[i] - 1 # elements correct position in array

            if 0 < nums[i] <= n and nums[i] != nums[correct_idx]:
                # if element is not in its place, then place it at its correct idx
                nums[i], nums[correct_idx] = nums[correct_idx], nums[i]
            
            else:
                i += 1
        
        # Step 2: Loop through to find the missing element
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        
        # Step 3: fall back
        return n+1
