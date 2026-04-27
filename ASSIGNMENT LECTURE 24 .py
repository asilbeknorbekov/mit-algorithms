import random
#Bogo sorting
def is_sorted(lst):
    return lst == sorted(lst)

def bogo_sort(L):
    count=0
    while not is_sorted(L):
        random.shuffle(L)
        count+=1
    return L,count
L=[2,3,6,889,4545,67]
#print("BOGO sorting")
#print(bogo_sort(L))

#BUBBLE sorting

def bubble_sort(L,detail=False):
    did_swap=True
    while did_swap:
        did_swap=False
        for i in range(1,len(L)):
            if L[i-1]>L[i]:
                did_swap=True
                L[i-1],L[i]=L[i],L[i-1]
            if detail==True:
                print(L)
        print()

#print("BUBBLE SORTING")
#L=[2,3,6,889,4545,67]
#print("L    ",L)
#bubble_sort(L,detail=True)
#print("Sorted L",L)


#Selection sorting

def selection_sort(L,detail=True):
    for i in range(len(L)):
        for j in range(i,len(L)):
            if L[j]<L[i]:
                L[i],L[j]=L[j],L[i]
            if detail==True:
                print(L)
        print()

#L=[7,2,3,6,8,4,7]
#print("L    ",L)
#selection_sort(L,detail=True)
#print("Sorted L",L)

#Merge sorting
def merge(left,right):
    result=[]
    i,j=0,0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    while (i<len(left)):
        result.append(left[i])
        i+=1
    while (i<len(right)):
        result.append(right[j])
        j+=1
    return result

def merge_sort(L):
    if len(L)<2:
        return L[:]
    else:
        middle=len(L)//2
        left=merge_sort(L[:middle])
        right=merge_sort(L[middle:])
        return merge(left,right)
        
        
        
    
