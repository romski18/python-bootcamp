KM_PER_MILE = 1.609

# TODO: Write km_to_miles(km) that returns km divided by KM_PER_MILE
# TODO: Write liters_per_100_km(liters, km) that returns liters used for every 100 km
# TODO: Add a main() that prints km_to_miles(100), and call it only when this file runs directly

def km_to_miles(km):
    return km / KM_PER_MILE

def liter_per_100_km(liters, km):
    return (liters / km) * 100

print(km_to_miles(100))

def main():
    result = km_to_miles(100)
    print(result)

if __name__ == "__main__":
    main()
