import xarray as xr

#load the original global climate dataset for 1991
dataset = xr.open_dataset("data/raw/global_1991.nc")

#extract nepal's surrounding geographical region
#latitude is descending and longitude is ascending
nepal_data=dataset.sel(
    latitude=slice(31,26),
    longitude=slice(80,89)
)

#inspect the dimensions of extracted dataset
print(nepal_data.sizes)

#verify the geographical extent of the extracted region.
print ("minimum latitude:", nepal_data.latitude.min().item())
print ("maximum latitude:", nepal_data.latitude.max().item())

print ("minimum longitude:", nepal_data.longitude.min().item())
print ("maximum longitude:", nepal_data.longitude.max().item())

'''inspect the nearest original coordinates to the requested boundaries
print(repr(dataset.latitude.sel(latitude=31, method="nearest").item()))
print(repr(dataset.latitude.sel(latitude=26, method="nearest").item()))'''

#save the regional dataset without modifying the original data
nepal_data.to_netcdf("data/processed/nepal_bbox_1991.nc")
