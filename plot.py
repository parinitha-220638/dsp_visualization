import matplotlib.pyplot as plt 
x=[1,2,3,4,5,6]
y=[10,20,30,50,60,70]

plt.fill_between(x,y,color="cyan",alpha=0.5)
plt.xlabel("xaxis")
plt.ylabel("ylabel")
plt.title("x vs y")
plt.show()


