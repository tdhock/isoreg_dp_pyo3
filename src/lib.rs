pub fn isoreg_dp(data_vec: &[f64], cluster_size_vec: &mut [i32], cluster_mean_vec: &mut [f64]) {
  let mut n_clusters = 0;
  for i in 0..data_vec.len() {
    let mut samples = 1;
    let mut total = data_vec[i];
    if !total.is_finite() {
      panic!("input data must be finite");
    }
    let mut mean = total;
    while n_clusters > 0 && mean <= cluster_mean_vec[n_clusters-1] {
      let csize = cluster_size_vec[n_clusters-1];
      samples += csize;
      total += (csize as f64)*cluster_mean_vec[n_clusters-1];
      mean = total/(samples as f64);
      n_clusters -= 1;
    }
    n_clusters += 1;
    cluster_size_vec[n_clusters-1] = samples;
    cluster_mean_vec[n_clusters-1] = mean;
  }
  for i in n_clusters..data_vec.len() {
    cluster_size_vec[i] = 0;
    cluster_mean_vec[i] = f64::INFINITY;
  }
}

#[pyo3::pymodule]
mod rust_ext {
  use numpy::PyArrayMethods;
  use pyo3::{
    Bound,  
    pyfunction,
    types::{PyDict, PyDictMethods},
  };

  use crate::isoreg_dp;

  #[pyfunction(name = "isoreg_dp_interface")]
  fn isoreg_dp_interface<'py>(data_arr: numpy::PyReadwriteArrayDyn<'py, f64>) -> Bound<'py, PyDict> {
    use numpy::PyUntypedArrayMethods;
    let cluster_size_arr = numpy::PyArray::from_vec(data_arr.py(), vec![0; data_arr.len()]);
    let cluster_mean_arr = numpy::PyArray::from_vec(data_arr.py(), vec![f64::INFINITY; data_arr.len()]);
    let dout = PyDict::new(data_arr.py());
    dout.set_item("cluster_size", &cluster_size_arr).unwrap();
    dout.set_item("cluster_mean", &cluster_mean_arr).unwrap();
    let mut cluster_size_rw = cluster_size_arr.into_readwrite();
    let mut cluster_mean_rw = cluster_mean_arr.into_readwrite();
    isoreg_dp(data_arr.as_slice().unwrap(), cluster_size_rw.as_slice_mut().unwrap(), cluster_mean_rw.as_slice_mut().unwrap());
    dout
  }
}
