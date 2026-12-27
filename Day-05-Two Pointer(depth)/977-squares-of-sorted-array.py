class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        ans = [i**2 for i in nums]

        ans = sorted(ans)

        return ans