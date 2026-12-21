a=[1,3,4,4,5,5,6,7] #brute force TC O(n^2)
b=[]
for i in range(len(a)):
    if a[i] not in b:
        b.append(a[i])
print(b)

c=[1,3,4,4,5,5,6,7] #better TC O(n),Time: O(n) average for set creation, plus O(n log n) for sorting
c1=list(set(c))
print(sorted(c1))

d=[1,3,4,4,5,5,6,7] #Optimal Time: O(n) — one traversal.
#space: O(1) — modifies the original list.
i=0
for j in range(1,len(d)):
    if d[i]!=d[j]:
        d[i+1]=d[j]
        i+=1
print(i+1) #represents the count of unique elements
print(d[:i+1]) #gives you those unique elements.
"""The key concept:
- We are not deleting duplicates.
- We are overwriting old positions.
- The first i+1 positions contain all unique elements.
- Everything after that is irrelevant to the answer.
That's why this algorithm achieves O(1) extra space without creating another list."""