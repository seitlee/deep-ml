
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    dot = 0
    sum = 0
    arr = []
    for i in range(0, len(v)):
        dot += v[i]*L[i]
        sum += L[i]*L[i]
    res = dot/sum;
    for item in L:
        arr.append(item*res)
    return arr;
    
