# Selection sort 

def selectionsort(alist):
    for i in range (len(alist)-1,0,-1):
        pos=0
        for loc in range (1,i+1):
            if alist[loc]>alist[pos]:
                pos=loc
            temp = alist[i]
            alist[i]=alist[pos]
            alist[pos]=temp
alist=[]
n=int(input("Enter number of element:"))
while (n>0):
    x=int(input("Enter element:"))
    alist.append(x)
    n=n-1
selectionsort(alist)
print(alist)