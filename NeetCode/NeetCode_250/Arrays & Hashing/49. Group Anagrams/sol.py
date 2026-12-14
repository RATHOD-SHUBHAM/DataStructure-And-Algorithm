# Tc: O(NKlogK) , N is the len of strs, and K is max length of each string
# Sc: O(NK)

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        letter_count = {}
        res = []

        for word in strs:
            sorted_word = tuple(sorted(word))


            # if sorted_word not in letter_count:
            #     letter_count[sorted_word] = []
            letter_count[sorted_word] = letter_count.get(sorted_word, [])
            letter_count[sorted_word].append(word)


        for values in letter_count.values():
            res.append(values)
        
        return res


# ========================================================================================s
   

# Tc: O(NKlogK) , N is the len of strs, and K is max length of each string
# Sc: O(NK)

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        n = len(strs)

        dic = collections.defaultdict(list)

        for ch in strs: # n
            key = sorted(ch) # KlogK

            dic[tuple(key)].append(ch)
        
        # return list(dic.values())
    
        op = []
        for key, val in dic.items():
            op.append(val)
        
        return op   

# ================================. Optimal Solution ========================================================s

# Tc: O(NK), n is len of string, K is max len of each string
# Sc: O(N)

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        n = len(strs)

        dic = {}

        for st in strs:
            ch = [0]  * 26

            for i in range(len(st)):
                ch[ord(st[i]) - ord('a')] += 1

            ch = tuple(ch)
            # if ch not in dic:
            #     dic[ch] = []
            dic[ch] = dic.get(ch, [])
            
            dic[ch].append(st)
        
        return list(dic.values())
        
        # op = []
        # for k, val in dic.items():
        #     op.append(val)
        
        # return op

# ================================. Optimal Solution: Using Collections ========================================================s

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        n = len(strs)

        dic = collections.defaultdict(list)

        for st in strs:
            ch = [0]  * 26

            for i in range(len(st)):
                ch[ord(st[i]) - ord('a')] += 1
            
            dic[tuple(ch)].append(st)
        
        return list(dic.values())
        # op = []
        # for k, val in dic.items():
        #     op.append(val)
        
        # return op
