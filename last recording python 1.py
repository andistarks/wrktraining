'''
Challenge: Optimize the function to handle large input lists efficiently.
==============================
Description: Develop a function called find_common_elements that takes two lists as input and returns a new list
containing elements that are common to both input lists.
'''

def find_common_elements(list1, list2):
    return list(set(list1) & set(list2))

a =[1,2,5,6,9,10]
b = [100,2,8,9,11,20]

print(find_common_elements(a, b))