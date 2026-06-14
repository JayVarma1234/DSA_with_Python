# Bubble sort 

def bubblesort(alist):
    for i in range (len(alist)-1):
        for j in range(0,len(alist)-1-i):
            if alist[j]>alist[j+1]:
                temp=alist[j]
                alist[j]=alist[j+1]
                alist[j+1]=temp

alist=[]
n=int(input("Enter number of elements:"))
while (n>0):
    x=int(input("Enter elements:"))
    alist.append(x)
    n=n-1
bubblesort(alist)
print(alist)