class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:

        max_sum = 0
        seen={}
        win_sum =0
        for i in range(k):
            win_sum += nums[i]
            if nums[i] not in seen:
                seen[nums[i]] =1
            else:
                seen[nums[i]] += 1
                

        if len(seen)  == k:
            max_sum = win_sum

        for i in range(k,len(nums)):
            win_sum = win_sum + nums[i] - nums[i-k]

            if seen[nums[i-k]] == 1 :
                seen.pop(nums[i-k])
            else:
                seen[nums[i-k]] -=1

            if nums[i] not in seen:
                seen[nums[i]] = 1
            else:
                seen[nums[i]] +=1

            
            if len(seen) == k :
                if win_sum > max_sum:
                    max_sum = win_sum

        return max_sum

            
            



        
        




            

        