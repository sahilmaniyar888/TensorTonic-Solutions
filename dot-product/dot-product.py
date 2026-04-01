import numpy as np

def dot_product(x, y):
    """
    Compute the dot product of two 1D arrays x and y.
    Must return a float.
    """
    
    # Convert to NumPy arrays
    x = np.array(x)
    y = np.array(y)

     # Compute dot product
    result = np.dot(x, y)
    
    return float(result)
    
    