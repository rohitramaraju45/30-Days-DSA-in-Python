class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        count = 0
        k=3
        if len(s) < 3:
            return 0

        seen={}
        for i in range(k):
            if s[i] not in seen:
                seen[s[i]] = 1
            else:
                seen[s[i]] += 1
        
        if len(seen) == 3:
            count += 1
        
        for i in range(k,len(s)):
            
            if seen[s[i-k]]  == 1 :
                seen.pop(s[i-k])
            else:
                seen[s[i-k]] -=1

            if s[i] not in seen:
                seen[s[i]] =1
            else:
                seen[s[i]] +=1  

            if len(seen) == 3:
                count +=1

        return count   
        

        