# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# list1 = [1,2,3,4]
# list2 = ["red", "green","blue"]
# combine_lists(list1, list2)

# def print_common_elements(list1, list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
# a=[1,2,3,4,5]
# b=[4,5,6,7,8]
# print_common_elements(a,b)

# def check_palindrome(a_list):
#     reversed_list = []
#     for elem in a_list:
#         reversed_list.insert(0, elem)
#     if a_list == reversed_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
# a=[1,2,3,2,1]
# b=[1,2,3]
# check_palindrome(a)
# check_palindrome(b)


# def second_largest(lst):
#     largest = max(lst)
#     second_largest= None
#     for elem in lst:
#         if elem != largest:
#             if second_largest == None or elem >second_largest:
#                 second_largest = elem
#     return second_largest
#
# print(second_largest([1,2,3,4,5]))


# def filter_range(lst):
#     new_lst = []
#     for item in lst:
#         if item >= 10 and item <= 50:
#             new_lst.append(item)
#
#     return new_lst
#
# print(filter_range([1,2,3,4,5,6,7,8,9,11,12,13,21,23,24,47,48,49,50]))

######################################################

#exam questions
# def interleaveStrings(s1, s2):
#     new = ""
#     for ch in range(len(s1)):
#         new += s1[ch] + s2[ch]
#     return new
#
# print(interleaveStrings("abc", "def"))


# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
#
#
# def is_strong(n):
#     total=0
#     for digit in str(n):
#         total += factorial(int(digit))
#     return total == n
# print(is_strong(10))
# print(is_strong(145))


# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score= int(input("enter a score: "))
# while score != -1:
#     if score >= 60:
#         passed+=1
#     else:
#         failed+=1
#     total+=score
#     count+=1
#     score = int(input("enter a score: "))
#
# print("passed:",passed)
# print("failed:",failed)
# if count == 0:
#     print("No score entred")
# else:
#     print("average:", total/count)


# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)

