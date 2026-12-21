a=[1,2,9,5,6,7]
for i in range(1,len(a)):
    if a[i]>=a[i-1]: #(2>=1)
        continue
    else:
        print(False)
        break
else:
    print(True)

