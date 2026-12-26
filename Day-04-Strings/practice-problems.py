# 1. Reverse a string.
# 2. Check palindrome.
# 3. Count vowels and consonants.
# 4. Convert uppercase/lowercase.
# 5. Find character frequency.
# 6. Remove spaces.
# 7. Reverse words.




# a = input('Enter a String : ')
# rev = ""
# for i in range(len(a)-1,-1,-1):
#     rev+=a[i]
# print(rev)





# a=input()

# if a == a[::-1]:
#     print('palindrome')
# else:
#     print('not a palindrome')
# left=0
# right=len(a)-1
# while left < right :
#     if a[left] != a[right]:
#         print('not a palindrome ')
#         break
#     left +=1
#     right -=1
# else:
#     print('palindrome')







# a=input()
# count_vowels =  0
# count_consonants =0
# for i in a:
#     if i in 'aeiouAEIOU':
#         count_vowels +=1
#     elif i.isalpha():
#         count_consonants +=1
# print('vowel count',count_vowels)
# print('consonant count',count_consonants)





# a=input()
# upper = a.upper() 
# lower = a.lower()

# print(lower , upper)






# a=input()
# freq = {}

# for i in a:
#     if i not in freq:
#         freq[i] =1
#     else:
#         freq[i] +=1

# print(freq)




# a=input().strip()
# new_s = ""
# for i in a:
#     if i != " ":
#         new_s += i
# print(new_s)



# a=input().split()
# left=0
# right = len(a)-1
# while left < right :
#     a[left],a[right] = a[right] , a[left]
#     left +=1
#     right -=1

# print(" ".join(a))