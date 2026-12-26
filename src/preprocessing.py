import xarray as xr

#load the regional climate dataset for preprocessing
dataset= xr.open_dataset("data/processed/nepal_bbox_1991.nc")

#inspect the dataset structure
print(dataset)

#inspect metadata associated with temperature
print("temperature attributes:")
print (dataset["t2m"].attrs)

#inspect metadata associated with precipitation
print("precipitation attributes:")
print (dataset["tp"].attrs)
