# Create a 2D matrix and print it.
# [ ] Print all elements row-wise.
# [ ] Print all elements column-wise.
# [ ] Calculate the sum of each row.
# [ ] Calculate the sum of each column.
# [ ] Find the main diagonal sum.
# [ ] Find the secondary diagonal sum.
# [ ] Find the largest element in a matrix.
# [ ] Find the smallest element in a matrix.
# [ ] Find the transpose of a matrix.


# ===============================================================================================================================
mat = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
# print(mat)




# for i in range(len(mat)):
#     for j in range(len(mat[0])):
#         print(mat[i][j],end=" ")
#     print()






# for j in range(len(mat[0])):
#     for i in range(len(mat)):
#         print(mat[i][j],end=" ")
#     print()






# for i in range(len(mat)):
#     total = 0
#     for j in range(len(mat[0])):
#         total += mat[i][j]

#     print(f'Row-{i+1} total :',total)






# for  j in range(len(mat[0])):
#     total = 0
#     for i in range(len(mat)):
#         total += mat[i][j]

#     print(f'Column-{j+1} total : {total}')




# diagonal_sum =0
# for i in range(len(mat)):
#     for j in range(len(mat[0])):
#         if i==j:
#             diagonal_sum += mat[i][j]

# print(diagonal_sum)







# n=len(mat)
# secondary_diagnal_sum =0
# for i in range(n):
#     for j in range(len(mat[0])):
#         if i +j == n-1 :
#             secondary_diagnal_sum += mat[i][j]

# print(secondary_diagnal_sum)






# largest = mat[0][0]
# for i in range(len(mat)):
#     for j in range(len(mat[0])):
#         if mat[i][j] > largest : 
#             largest = mat[i][j]

# print(largest)





# smallest = mat[0][0]
# for i in range(len(mat)):
#     for j in range(len(mat[0])):
#         if mat[i][j] < smallest : 
#             smallest = mat[i][j]

# print(smallest)




# for j in range(len(mat[0])):
#     for i in range(len(mat)):
#         print(mat[i][j],end=" ")
#     print()