import xarray as xr

#load the regional climate dataset for preprocessing
dataset= xr.open_dataset("data/processed/nepal_bbox_1991.nc")

#inspect the dataset structure
print(dataset)
