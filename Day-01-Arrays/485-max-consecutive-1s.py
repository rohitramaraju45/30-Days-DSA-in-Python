class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        #always think about both occasions  1. max one's may be in middle or at the end
        max_count = running_count = 0

        for i in nums:
            if i == 1:
                running_count +=1
            else:
                if max_count < running_count:
                    max_count = running_count    #thinking about middile of the array
                running_count =0

        if running_count > max_count :
            max_count = running_count         #this is for end of the array

        return max_count
