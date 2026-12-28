class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        max_avg = float('-inf')

        window_sum =0
        for i in range(k):
            window_sum += nums[i]
        window_avg = window_sum / k
        max_avg = window_avg


        for i in range(k,len(nums)):
            window_sum = window_sum + nums[i] - nums[i-k]
            window_avg = window_sum / k
            if window_avg > max_avg :
                max_avg = window_avg
        return max_avg


        