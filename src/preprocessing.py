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

#inspect missing values in temperature data
print("missing temperature values:")
print(dataset["t2m"].isnull().sum().item())

#inspect missing values in precipitation data
print("missing precipitation values:")
print(dataset["tp"].isnull().sum().item())