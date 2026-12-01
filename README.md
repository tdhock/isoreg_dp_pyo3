Demo of calling a rust-numpy function in Python

Adapted from [pyo3/rust-numpy/examples/simple](https://github.com/PyO3/rust-numpy/tree/main/examples/simple).

# Compile and test

Running `nox` inside this directory creates a virtualenv,
installs Python dependencies and the extension into it
and executes the tests from `tests/test_exp.py`.

# Related work

[`isoreg_dp_rust`](https://github.com/tdhock/isoreg_dp_rust) has a command line interface to the same `isoreg_dp()` rust function.
