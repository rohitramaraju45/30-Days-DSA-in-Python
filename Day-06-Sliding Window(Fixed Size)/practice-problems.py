# Problem 1: Find the Sum of Every Subarray of Size K
# Task: Given an integer array and an integer K, find the sum of every continuous subarray of size K.

# arr=[1,2,3,4,5]
# k=1
# result = []

# window_sum = 0
# for i in range(k):
#     window_sum += arr[i]
# result.append(window_sum)

# for i in range(k,len(arr)):
#     window_sum = window_sum - arr[i-k] +arr[i]
#     result.append(window_sum)

# print(result)





# Problem 2: Find Maximum Sum of a Subarray of Size K
# Task: Find the maximum sum among all continuous subarrays of size K.

# arr=[-2,-3,-1,-5]
# k=2
# max_sum = float('-inf')

# window_sum=0
# for i in range(k):
#     window_sum += arr[i]
# max_sum = window_sum

# for i in range(k,len(arr)):
#     window_sum = window_sum - arr[i-k] + arr[i]
#     if window_sum > max_sum:
#         max_sum=window_sum

# print(max_sum)






# Problem 3: Find Minimum Sum of a Subarray of Size K
# Task: Find the minimum sum among all continuous subarrays of size K.

# arr=[-2,-3,-1,-5]
# k=2
# min_sum = float('inf')
# window_sum =0
# for i in range(k):
#     window_sum += arr[i]
# min_sum = window_sum

# for i in range(k,len(arr)):
#     window_sum = window_sum - arr[i-k] +arr[i]
#     if window_sum < min_sum :
#         min_sum = window_sum
# print(window_sum)







# Problem 4: Find the Average of Every Window of Size K
# Task: Find the average of every continuous subarray of size K.

# arr=[1,2,3,4,5]
# k=2
# avg=[]

# window_sum=0
# for i in range(k):
#     window_sum += arr[i]
# window_avg = window_sum / k
# avg.append(window_avg)

# for i in range(k,len(arr)):
#     window_sum =window_sum +arr[i] -arr[i-k]
#     window_avg = window_sum /k
#     avg.append(window_avg)

# print(avg)




# Problem 5: Count the Number of Vowels in Every Window of Size K
# Task: Given a string and an integer K, count the number of vowels in every continuous substring of size K.

a='abciiidef'
k=3
a=list(a)
count = []

window_count =0
for i in range(k):
    if a[i] in 'aeiouAEIOU' :
        window_count +=1
count.append(window_count)

for i in range(k,len(a)):
    if a[i-k] in 'aeiouAEIOU' : 
        window_count -=1
    if a[i] in 'aeiouAEIOU':
        window_count +=1

    count.append(window_count)
print(count)



