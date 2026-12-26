class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        op=""
        smallest_len = len(strs[0])

        for i in strs:
            if len(i) < smallest_len :
                smallest_len = len(i)

        for i in range(smallest_len):
            element = strs[0][i]

            for j in range(len(strs)):
                if strs[j][i] != element:
                    return op   #if mismatch found return the output no need to check further conditions
                #initially i used break but if mismatch found it was ok for the char but later it still tries to append matching chars. 
            else:
                op += element
        

        return op
