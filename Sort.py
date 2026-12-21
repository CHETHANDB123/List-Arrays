# a=[9.8,6,3,1,0]
# a.sort()
# print(a)


#SWAP
a = [5, 2, 8, 1, 4]
n = len(a)
for i in range(n):
    for j in range(0, n-i-1):
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]
print(a)


