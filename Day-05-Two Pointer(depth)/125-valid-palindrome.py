class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s =''
        s=s.lower()
        for i in s:
            if i.isalnum():
                new_s +=i.lower()
        
        
        left=0
        right=len(new_s)-1

        while left<right:
            if new_s[left] != new_s[right] :
                return False
            
            left+=1
            right-=1

        return True
        