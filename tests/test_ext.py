import numpy as np
from rust_ext import isoreg_dp_interface
import pytest

def test_isoreg_dp_interface_in4_out4():
    x = np.array([1.0, 2, 3, 4])
    computed = isoreg_dp_interface(x)
    expected_size = np.array([1, 1, 1, 1])
    expected_mean = np.array([1.0, 2, 3, 4])
    np.testing.assert_array_equal(computed["cluster_size"], expected_size)
    np.testing.assert_array_equal(computed["cluster_mean"], expected_mean)

def test_isoreg_dp_interface_in4_out3():
    x = np.array([1.0, 2, 4, 3])
    computed = isoreg_dp_interface(x)
    expected_size = np.array([1, 1, 2, 0])
    expected_mean = np.array([1, 2, 3.5, np.inf])
    np.testing.assert_array_equal(computed["cluster_size"], expected_size)
    np.testing.assert_array_equal(computed["cluster_mean"], expected_mean)

def test_isoreg_dp_interface_in4_out1():
    x = np.array([1.0, 2, 0, -3])
    computed = isoreg_dp_interface(x)
    expected_size = np.array([4, 0, 0, 0])
    expected_mean = np.array([0, np.inf, np.inf, np.inf])
    np.testing.assert_array_equal(computed["cluster_size"], expected_size)
    np.testing.assert_array_equal(computed["cluster_mean"], expected_mean)

def test_isoreg_dp_interface_error():
    x = np.array([1.0, 2, 4, np.inf])
    with pytest.raises(BaseException):
        isoreg_dp_interface(x)
