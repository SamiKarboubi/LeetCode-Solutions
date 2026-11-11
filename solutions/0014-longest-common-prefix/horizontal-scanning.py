class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        result = strs[0]
        for i in range(1,len(strs)):
            j=0
            while j < min(len(result),len(strs[i])) and result[j] == strs[i][j]:
                j += 1
            result = result[:j]
        return result

        

