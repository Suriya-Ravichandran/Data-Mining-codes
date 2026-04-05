import numpy as np

X = np.array([[1,0,1],[1,1,0],[0,1,1],[1,0,0]])
y = np.array([1,0,1,0])
test = np.array([1,0,1])

probs = []
for c in np.unique(y):
    Xc = X[y==c]
    prior = len(Xc)/len(X)
    mean = Xc.mean(0)
    var = Xc.var(0)+1e-9

    prob = prior * np.prod((1/np.sqrt(2*np.pi*var)) *
                          np.exp(-((test-mean)**2)/(2*var)))
    probs.append(prob)

print("Predicted Class:", np.argmax(probs))
