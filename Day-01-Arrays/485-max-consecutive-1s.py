class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_count = running_count = 0

        for i in nums:
            if i == 1:
                running_count +=1
            else:
                if max_count < running_count:
                    max_count = running_count
                running_count =0

        if running_count > max_count :
            max_count = running_count

        return max_count