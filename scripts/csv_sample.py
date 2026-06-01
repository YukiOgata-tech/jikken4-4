import numpy as np
import csv
n=1000
div=10000
time=[]
x = np.linspace(0,np.pi,n)
s=np.sin(20*x)
ntime = list(range(n))
for i in range(len(ntime)):
    time.append(float(ntime[i])/div)
data=list(zip(time,s))
with open('sample.csv','w') as f:
    writer = csv.writer(f,lineterminator="\n")
    writer.writerows(data)
