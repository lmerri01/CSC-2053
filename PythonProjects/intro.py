print("Hello World")
#this is a comment
'''This will be a multi line comment
it will continue until I type outside of the quotes'''
#This is a variable
x=100
y=5.5
z="hello"
#unlike in C++ the interpreter automatically interprets the data type
x=100/10
print(int(x))#This converts it to an integer
#floor division uses //
x=100//10
print(x)
#** does exponents
if x>10:
    x=5
    y=10
print(x)
print(y)
print(x+y)
#I remember ifs, elifs, and elses
for i in range(5):
    print(i)
list=[1,2,3,4,5]
for i in range(len(list)):
    print(i,list[i])
for i, val in enumerate(list):
    print(i,val)

#In class lab excercise 
for i in range(20):
    if i%3==0:
        print(i)

sum=0;  
n=0;    
while n<=50:
    if n%2==0:
        sum+=i
    n+=1

print(sum)

list2=[5,8,2,15,10,3,7]
for i in range(len(list2)):
    if list2[i]>5:
        print(list2[i])

def swap(x,y):
    temp=x
    x=y
    y=temp

a=5 
b=10
swap(a,b)
print(a)
print(b)