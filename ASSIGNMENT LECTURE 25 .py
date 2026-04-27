import matplotlib.pyplot as plt
import random
nVals=[]
linear=[]
cubic=[]
exponential=[]

for i in range(30):
   nVals.append(i)
   linear.append(i)
   cubic.append(i**3)
   exponential.append(1.5**i)

#plt.plot(nVals,linear)
#plt.show(block=True)

testSample=[]
testSample2=[]
for i in range(25):
    testSample.append(i)
    testSample2.append(i**2)

random.shuffle(testSample)
random.shuffle(testSample2)

#plt.plot(testSample,testSample2)
#plt.show(block=True) 

#plt.scatter(testSample,testSample2)
#plt.show(block=True) 


#plt.figure("figure1")
#plt.plot(nVals,linear)
#plt.figure("figure1")
#plt.plot(cubic,exponential)
#plt.show(block=True) 


months=range(1,13,1)
Tashkent=[34,35,24,28,23,23,21,22,20,29,30,32]
plt.plot(months,Tashkent,".r--",label="Tashkent",linewidth=10)
Jizzakh=[34,37,28,29,25,22,24,22,21,28,32,31]
plt.plot(months,Jizzakh,"*b-",label="Jizzakh",linewidth=15)
Samarqand=[35,31,38,24,29,21,22,20,21,28,32,31]
plt.plot(months,Samarqand,"og-.",label="Samarqand",linewidth=5)
plt.title("Ave. Temperature")
plt.xlabel("Month")
plt.ylabel("Degrees C")
plt.xlim(1,12)
plt.xticks(range(1,13))
plt.xticks((range(1,13)),("Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"))
plt.legend(loc="best",fontsize=20)
plt.grid()
plt.show(block=True)


def getUSPop(filename):
    infile=open(filename,"r")
    dates,pops=[],[]
    for i in infile:
        line=""
        for c in i:
            if c in "0123456789"
              line+=c
       line=line.splite(" ")
       dates.append(int(line[0])
       pops.append(int(line[0])
    return dates, pops

dates,pops=getUSPop("lec25_USpoppulation.txt")
plt.plot(dates,pops)
plt.title("Population in What Is Now U.S.\n"+\
          "(Native Am,Excluded Before 1860)")
plt.x;ebal("Year")
plt.ylebal("Popultion")
plt.samilogy() 










