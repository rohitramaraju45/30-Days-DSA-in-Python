class Solution:
    def reverseWords(self, s: str) -> str:
        s=s.split()
        s=s[::-1]                           #0 ms solution
        
        # left = 0 
        # right =len(s)-1
        # while left < right :
        #     s[left],s[right] =s[right],s[left]
        #     left +=1
        #     right -=1                      # 1 ms solution

        return " ".join(s)
        