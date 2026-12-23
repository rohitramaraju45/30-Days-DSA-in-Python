arr = [1,2,3,4,5,6,7,8]
for i in arr:
    print(i)





arr = [1,2,3,4,5,6,7,8]
total = 0
for i in arr:
    total+=i
print(total)




arr = [1,2,3,4,5,6,7,8]
maximum = arr[0]
for i in arr:
    if i > maximum:
        maximum=i
print(maximum)




arr = [1,2,3,4,5,6,7,8]
minimum = arr[0]
for i in arr:
    if i < minimum : 
        minimum=i
print(minimum)




arr = [1,2,3,4,5,6,7,8]
odd_count = even_count =0
for i in arr:
    if i % 2==0:
        even_count+=1
    else:
        odd_count+=1
print('even count :',even_count)
print('odd count :',odd_count)





arr = [1,2,0,3,4,5,0,7,8,-1,-2,-3,-4,-4,0,6,]
positive_count = negative_count = zero_count = 0
for i in arr:
    if i > 0:
        positive_count+=1
    elif i < 0:
        negative_count +=1
    else:
        zero_count +=1

print(f"Positive count : {positive_count} \nNegative count :  {negative_count} \nZero count : {zero_count}")






arr = [1,2,3,4,5,6,7,8]
target = 7
for i in range(len(arr)):
    if arr[i] == target:
        print(i)
        break
else:
    print('Target Not Found')







arr = [1,2,3,4,5,6,7,8]
print('Current Array : ',arr)
index = int(input("Enter the Index to change : "))
if index > len(arr)-1 or index < - len(arr):
    print('Index Out of Range')
    

updated_element = int(input("Enter element : "))
arr[index] = updated_element
print('Updated Array : ',arr)






arr = [1,2,3,4,5,6,7,8]
print('Current array :', arr)
index = int(input("Enter the Index to change : "))
if index > len(arr)-1 or index < - len(arr):
    print('Index Out of Range')

inserted_element = int(input("Enter element : "))
arr.insert(index,inserted_element)
print('Updated array :',arr)







arr = [1,2,3,4,5,6,7,8]
print('Current array :', arr)
index = int(input("Enter the Index to delete : "))
if index > len(arr)-1 or index < - len(arr):
    print('Index Out of Range')

arr.pop(index)
print('Updated array :',arr)






