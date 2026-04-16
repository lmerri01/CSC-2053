#Leslie Merrill
#Sources
#https://www.w3schools.com/python/ref_random_randint.asp
import random

'''This first function will take a list of strings and return the number of strings that
 start with lowercase vowels'''
def num_vowels(list):
    count=0
    for i in range(len(list)):
        string=list[i]
        if string[0]=='a'or string[0]=='e'or string[0]=='i'or string[0]=='o' or string[0]=='u':
            count+=1
    return count

'''This next function takes 3 integers and returns a list of random integers all within
 the specified range'''
def random_numbers(nums, min,max):
    list=[]
    for i in range(nums):
        num=random.randint(min,max)
        list.append(num)
    return list

#Testing function num_vowels
listA=["apple", "banana", "orange", "grapes"]
listB=["broccoli", "zucchini","brussel sprouts" ,"onions"]
listC=["yellow","blue","orange","green","indigo"]
val=num_vowels(listA)
print(val)
val=num_vowels(listB)
print(val)
val=num_vowels(listC)
print(val)
#Testing function for random numbers
print(random_numbers(5,0,100))
print(random_numbers(10,10,30))
print(random_numbers(6,12,90))



