import numpy as np
import rust_ext
y = np.array([2.0, 3.0])
rust_ext.axpy(2.0, np.array([0.0, 1.0]), y)
dir(rust_ext)
rust_ext.mult(2.0, y)
dvec = np.array([1.0, 2, 4, 3])
rust_ext.isoreg_dp_interface(dvec)
