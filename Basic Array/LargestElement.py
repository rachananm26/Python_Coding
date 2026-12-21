a=[1,4,5,6,5,4]
length=len(a)
a.sort() #brute force,time complexity O(n long(n)) since its sorting
print(a[length-1])

#Optimal,time complexity O(n) since its traverse each element
largest=0
for i in range(len(a)):
    if a[i]>largest:
        largest=a[i]
print(largest)