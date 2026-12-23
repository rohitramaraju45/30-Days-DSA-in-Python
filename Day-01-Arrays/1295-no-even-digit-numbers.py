class Solution(object):
    def findNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = 0
        for i in nums : 
            digit_count = 0
            i = abs(i)
            while i > 0:
                digit_count +=1
                i //= 10
            
            if digit_count % 2 == 0:
                count+=1
            
        return count
        