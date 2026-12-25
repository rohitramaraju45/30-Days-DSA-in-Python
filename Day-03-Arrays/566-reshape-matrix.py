# class Solution:
#     def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
#         m = len(mat)
#         n= len(mat[0])

#         if m*n != r *c :
#             return mat

#         result=[]
#         row=[]
#         for i in range(m):
#             for j in range(n):
#                 element = mat[i][j]
#                 if len(row) <= c:
#                     row.append(element)
                
#                 if len(row) == c :
#                     result.append(row)
#                     row=[]

#         return result
        