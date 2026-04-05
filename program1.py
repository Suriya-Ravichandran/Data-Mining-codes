import numpy as np
from scipy.cluster.hierarchy import linkage, dendrogram
import matplotlib.pyplot as plt

points = np.array([
    [1,2],[2,3],[3,1],[6,5],[7,7],
    [8,6],[9,8],[5,4],[4,6],[2,2]
])

Z= linkage(points, method='single')

dendrogram(Z)
plt.title("Hierarchical Clustering")
plt.show()
