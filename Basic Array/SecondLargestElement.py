a=[1,4,9,6,4,9] #when we have duplicates
#Brute force
a.sort() #TC (n long n)
n=len(a)
largest=a[n-1]
for i in range(n): #TC O(n) total TC  N log(n)+N
    if a[i] != largest:
        sec_largest=a[i]
print(sec_largest)
#if array element is same there will be no second largest[1,1,1,1]

#better ,total O(2n)
arr=[1,4,7,5,6,7,9]
lar=0
sec_lar=-1
for i in range(len(arr)): #TC O(N)
    if arr[i]>lar:
        lar=arr[i]

for i in range(len(arr)): #TC O(N)
    if arr[i]>sec_lar and arr[i]!=lar:
        sec_lar=arr[i]
print(sec_lar)

#optimal TC O(n)
#First if: A new largest number is found. Move the old largest into second-largest.
#Second if: A number is not the largest, but it may be the new second-largest.
a1=[1,4,7,5,6,8,9,6,54,8]
largest1=a1[0]
second_lar1=-1
for i in range(len(a1)):
    if a1[i]>largest1:
        second_lar1=largest1
        largest1=a1[i]
    if a1[i]<largest1 and a1[i]>second_lar1:
        second_lar1=a1[i]
print(second_lar1)