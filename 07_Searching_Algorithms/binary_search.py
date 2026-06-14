# Binary search (on a sorted array)

def binarysearch(items,value):
    lb=0
    ub=len(items)-1
    while lb<=ub:
        mid=int((lb+ub)/2)
        if items[mid]==value:
            return mid
        elif value<items[mid]:
            ub=mid-1
        else:
            lb=mid+1
    return-1

items=list()
num=int(input("Enter no. of elements in the list:"))
print("Enter elements in sorted order:")
for i in range(0,num):
    n=int(input("Enter a element:"))
    items.append(n)
    
choice = 'y'
while choice == 'y':
    s=int(input("Enter element to be searched:"))
    i= binarysearch(items,s)
    if i == -1:
        print("Value not found")
    else:
        print("Value found at position{}".format(i))
    choice = input("do you want to continue?y/n")