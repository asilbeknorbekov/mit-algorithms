def pair_div(L1,L2):
    DivL=[]
    for i in range(len(L1)):
        try:
           L=L1[i]/L2[i]
        except:
            raise ValueError
        else:
            DivL.append(L)
    return DivL
L1=[1,2,3,4]
L2=[1,2,3,0]
#print(pair_div(L1,L2))
def pair_div1(L1,L2):
    DivL=[]
    for i in range(len(L1)):
        try:
           DivL.append(L1[i]/L2[i])
        except:
            print("Something is wrong")
    return DivL
L1=[1,2,3,4]
L2=[1,2,3,0]
#print(pair_div1(L1,L2))

def pair_div2(L1,L2):
    DivL=[]
    assert len(L1)!=0 , "empty list!"
    assert len(L2)!=0 , "empty list!"
    assert len(L1)==len(L2), "Not same length!"
    for i in range(len(L1)):
        try:
           L=L1[i]/L2[i]
        except:
            raise ValueError
        else:
            DivL.append(L)
    return DivL
L1=[1,2,3,4]
L2=[]
print(pair_div2(L1,L2))
            
##############################################
################### AT HOME ###################
################################################
def pairwise_div(L1, L2):
    """ Lnum and Ldenom are non-empty lists of equal lengths
        containing numbers
    Returns a new list whose elements are the pairwise 
    division of an element in Lnum by an element in Ldenom. 
    Raise a ValueError if L2 contains 0 or if the code can't 
    perform the division for some reason. """
    DivL=[]
    assert len(L1)!=0 , "empty list!"
    assert len(L2)!=0 , "empty list!"
    assert len(L1)==len(L2), "Not same length!"
    for i in range(len(L1)):
        try:
           L=L1[i]/L2[i]
        except:
            raise ValueError
        else:
            DivL.append(L)
    return DivL
L1=[1,2,3,4]
L2=[1,2,3,0]
#print(pair_div(L1,L2))
    

