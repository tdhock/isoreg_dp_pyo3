import numpy as np
from rust_ext import isoreg_dp_interface
import pytest

def test_isoreg_dp_interface_error():
    x = np.array([1.0, 2, 4, np.inf])
    with pytest.raises(BaseException):
        isoreg_dp_interface(x)

def test_isoreg_dp_interface_works():
    x = np.array([1.0, 2, 4, 3])
    computed = isoreg_dp_interface(x)
    expected_size = np.array([1, 1, 2, 0])
    expected_mean = np.array([1, 2, 3.5, np.inf])
    np.testing.assert_array_equal(computed["cluster_size"], expected_size)
    np.testing.assert_array_equal(computed["cluster_mean"], expected_mean)


