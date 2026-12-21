#when d is greater than n d=d%n 	Handles rotation counts greater than array length
# TC =O(n+d) SC=O(d) because we using new temp array
a=[1,2,3,4,5,6,7] #brute TC=O(d)
d=2
n=len(a)
if n>0:
    d=d%n
    temp=[]
    for i in range(0,d):
     temp.append(a[i])
    for i in range(d,len(a)): #0(n-d)
     a[i-d]=a[i]
#j=0 ,a[i]=temp[j] j+=1
    for i in range(n-d,len(a)): #0(d)
     a[i]=temp[i-(n-d)]
    print(a)

#optimal without using any extra array

"""arr=[1,2,3,4,5,6,7]
d=2
n=len(arr)
def reverse(arr,start,stop):
    end=stop-1

    while start<end:
"""

