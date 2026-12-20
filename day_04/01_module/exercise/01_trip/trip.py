# TODO: Import km_to_miles and liters_per_100_km from converter

from converter import km_to_miles, liter_per_100_km

distance = 250
fuel = 20

# TODO: Print "250 km is 155.4 miles"
distance_miles = km_to_miles(distance)
print(f"{distance}km is {distance_miles} miles")


# TODO: Print "Fuel use: 8.0 L per 100 km"
fuel_use = liter_per_100_km(distance, fuel)
print(f"Fuel use: {fuel_use} liters per 100 km")


