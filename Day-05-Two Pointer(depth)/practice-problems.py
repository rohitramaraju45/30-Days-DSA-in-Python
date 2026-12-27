#	Practice problem
# 1	Check whether an array is palindrome
# 2	Reverse an array using two pointers
# 3	Find target-sum pair in sorted array
# 4	Remove duplicates from sorted array
# 5	Move all zeros to the end
# 6	Find a pair with a given difference







# # arr=[1, 2, 3, 2, 1]
# arr=[5, 5, 4, 5]
# left = 0 
# right = len(arr)-1
# while left < right:
#     if arr[left] != arr[right]:
#         print('not a palindrome')
#         break
#     left+=1
#     right-=1

# else:
#     print('palindrome')




# arr=[1,2,3,4,5,6]
# left=0
# right=len(arr)-1
# while left < right :
#     arr[left],arr[right] = arr[right],arr[left]
#     left+=1
#     right-=1

# print(arr)








# arr=[1, 2, 4, 6, 8, 9]
# print('Array :',arr)
# target = int(input('Enter target value : '))

# left=0
# right=len(arr)-1

# while left < right :
#     if arr[left] + arr[right]  < target :
#         left+=1
#     elif arr[left] + arr[right]  > target :
#         right-=1
#     elif arr[left] + arr[right]  == target :
#         print(arr[left],arr[right])
#         break
# else:
#     print('no pair')




# arr=[0,0,1,1,2,3,3]
# slow=0
# for fast in range(len(arr)):
#     if arr[fast] != arr[slow]:
#         slow +=1
#         arr[slow],arr[fast]=arr[fast],arr[slow]
# print(slow,arr[:slow+1])





# arr=[0, 0, 0, 1]
# slow=0
# for fast in range(len(arr)):
#     if arr[fast] !=0:
#         arr[slow],arr[fast] = arr[fast],arr[slow]
#         slow+=1
# print(arr)







# Task: Given an array and a target difference k, find whether there exists a pair of distinct elements whose absolute difference equals k.

# arr=[1,5,3,4,2]
# k=2
# sort_arr = sorted(arr)
# print(sort_arr)
# #1,2,3,4,5
# left=0
# right=len(sort_arr)-1

# while left < right:
#     if sort_arr[right]-sort_arr[left] > k:
#         right-=1
#     if sort_arr[right]-sort_arr[left] < k:
#         left-=1
#     if sort_arr[right]-sort_arr[left] == k:
#         print('True')
#         break
# else:
#     print('no pair')

    
    

