import numpy as np
import math 

def merge(A, p, q, r):
    print(f'p: {p}, q: {q}, r: {r}')
    # np.append returns a new array, so L and R are copies of A
    # math.inf marks the end of each half
    L = np.append(A[p:q+1], math.inf)
    R = np.append(A[q+1:r+1], math.inf)

    i = 0
    j = 0
    for k in range(p, r+1):
        if L[i]<=R[j]:
            A[k] = L[i]
            i +=1
        else:
            A[k]=R[j]
            j+=1

def merge_sort(A, p, r):
    if p<r:
        q = (p+r)//2
        merge_sort(A, p, q)
        merge_sort(A, q+1,r)
        merge(A, p, q, r)
    

rng = np.random.default_rng(seed = 42)
arr1= rng.integers(low=0, high=100, size=16)
print(arr1)
merge_sort(arr1, 0, len(arr1)-1)
print(arr1)
