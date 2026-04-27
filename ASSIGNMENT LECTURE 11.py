#LECTURE

l=[1,2,3,4,5]
l_new=l [:]
#print(l)
#print(l_new)


def creating_new():
  A=[1,2,2,4,5]
  a=A[:]
  a.clear()
  for i in range(len(A)):
    if A[i]!=2:
        a.append(A[i])
  return a
#print(creating_new())#------> working!



def remove_all(L,e):
    while e in L:
        L.remove(e)
    return L
L=[1,2,4,4,5,6,7,8,9]
e=4
#print("While Loop= ",remove_all(L,e))#----->[1,2,3,4,5,6,7,8,9]
def remove_all_forloop(L,e):
        for i in L:
          if i==e:
             L.remove(e)
        return L
L=[1,2,2,2,2]
e=2 
#print("For Loop= ",remove_all(L,e))#----->[1]
    
def remove_dups(L1,L2):
    for e in L1:
        if e in L2:
            L1.remove(e)
    return L1
L1=[10,20,30,40]
L2=[10,20,50,60]
#print(remove_dups(L1,L2))---> [20,20,40,50]----> mistake in code 


def remove_dups(L1,L2):
    L1_copy=L1[:]
    for e in L1_copy:
        if e in L2:
            L1.remove(e)
    return L1
L1=[10,20,30,40]
L2=[10,20,50,60]
#print(remove_dups(L1,L2))#---> [40,50]---> correct!

############################################
################### AT HOME ######################
############################################
def repeat(L, n):
    """ L is a list of ints
        n is a positive int
    Mutates L to contain whatever elements L has right now repeated n times. """
    L_copy=L[:]
    for i in range(1,n):
        L.extend(L_copy)
    return L
    
#Lin = [1,2,3]
#repeat(Lin, 3)
#print(Lin)    # prints [1, 2, 3, 1, 2, 3, 1, 2, 3]

# Think about why the following solution does not work!
def repeat(L, n):
    """ L is a list of ints
        n is a positive int
    Mutates L to contain whatever elements L has right now repeated n times. """
     
    Lnew = []
    for i in range(n):
        for e in L:
            Lnew.append(e)
    Lin.clear()
    Lin.extend(Lnew)  # hint, even thought we reuse the name Lin here, we make it point to a NEW object!
    
#Lin = [1,2,3]
#repeat(Lin, 3)
#print(Lin)   # prints [1, 2, 3] which is wrong!

