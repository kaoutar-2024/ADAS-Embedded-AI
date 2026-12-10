import numpy as np
def synthetic():
    a=np.zeros((100,100),dtype=np.uint8)
    a[20:50,30:60]=255
    return a
def bright_fraction(image):
    return float(np.mean(image > 128))
