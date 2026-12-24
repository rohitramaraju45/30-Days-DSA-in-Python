arr=[1,2,3,4,5]
print('Current Array :',arr)
index = int(input('Enter Index to insert :'))
value = int(input('Enter value :'))

arr.insert(index,value)
print('updated Array :',arr)



arr=[1,2,3,4,5]
print('Current Array :',arr)
index = int(input('Enter Index to  deleta:'))
value = int(input('Enter value :'))

arr.pop(index)
print('updated Array :',arr)





arr=[1,2,3,2,4,2]
target=2
result=[]
for i in range(len(arr)):
    if arr[i]==target:
        continue
    result.append(arr[i])
print(result)




arr=[4,0,5,0,2,0,8]
slow=0
for fast in range(len(arr)):
    if arr[fast] !=0:
        arr[slow],arr[fast] =arr[fast],arr[slow]
        slow+=1
print(arr)




arr=[0,0,1,1,2,2,3,3]
slow=0
for fast in range(len(arr)):
    if arr[slow] != arr[fast]:
        slow+=1
        arr[slow],arr[fast]=arr[fast],arr[slow] 
print(arr)




arr=[0,-1,0,-2,3]
pos=[]
neg=[]
for i in arr:
    if i >=0:
        pos.append(i)
    else:
        neg.append(i)
print(pos+neg)



arr=[1,2,3,4,5]
k=int(input('enter k value : '))
k=k%len(arr)

arr[:] = arr[-k:] + arr[:-k]
print(arr)