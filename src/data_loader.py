import xarray as xr
dataset = xr.open_dataset("data/raw/global_1991.nc")
print(dataset)