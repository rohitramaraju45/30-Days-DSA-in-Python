class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        count=0
        window_sum=0
        for i in range(k):
            window_sum +=arr[i]
        window_avg = window_sum / k
        if window_avg >= threshold :
            count+=1

        for i in range(k,len(arr)):
            window_sum = window_sum + arr[i] - arr[i-k]
            window_avg = window_sum / k
            if window_avg >= threshold :
                count+=1
        
        return count

        t665