import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    transposeX = []
    for i in range(0, len(X[0])):
        row = []
        for j in range(0, len(X)):
            row.append(X[j][i])
        transposeX.append(row)
    
    combineDown = np.dot(transposeX, X)
    combineUp = np.dot(transposeX, y)
    result = np.dot(np.linalg.inv(combineDown), combineUp)
    return result


