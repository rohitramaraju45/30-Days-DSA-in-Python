class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        p_sum =0
        s_sum =0
        n=len(mat)

        for i in range(n):
            for j in range(len(mat[0])):
                if i==j:
                    p_sum += mat[i][j]
                elif i+j == n-1 : 
                    s_sum += mat[i][j]
                
        return p_sum + s_sum