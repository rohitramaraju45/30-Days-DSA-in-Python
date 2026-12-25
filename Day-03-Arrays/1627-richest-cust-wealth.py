class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        max_sum =0
        for i in range(len(accounts)):
            row_sum=0
            for j in range(len(accounts[0])):
                row_sum += accounts[i][j]

            if row_sum > max_sum :
                max_sum = row_sum

        return max_sum