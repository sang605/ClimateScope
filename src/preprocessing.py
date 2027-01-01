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

#inspect temperature statistics before unit conversion
print("minimum temperature(k):", dataset["t2m"].min().item())
print("maximum temperature(k):", dataset["t2m"].max().item())
print("mean temperature(k):", dataset["t2m"].mean().item())

#convert temperature from Kelvin to Celsius
temperature_celsius= dataset["t2m"] -273.15

#update metadata to reflect the converted units
temperature_celsius.attrs= dataset["t2m"].attrs.copy()
temperature_celsius.attrs["units"]= "degC"
temperature_celsius.attrs.pop("GRIB_units", None)

#inspect temperature statistics after conversion
print("minimum temperature(C):", temperature_celsius.min().item())
print("maximum temperature(C):", temperature_celsius.max().item())
print("mean temperature(C):", temperature_celsius.mean().item())

#verify converted units
print("converted units:", temperature_celsius.attrs["units"])
