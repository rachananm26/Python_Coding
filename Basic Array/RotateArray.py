a=[1,3,4,5,6,8] #TC O(n) ,extra space [1],space used in problem a[]
temp=a[0] #store in temp then add at end(n-1)
for i in range(1,len(a)):
    a[i-1]=a[i]
a[len(a)-1]=temp
print(a)
print(len(a))