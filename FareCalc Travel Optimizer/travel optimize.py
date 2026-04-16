def calc_fare(km, cab_type, hour):
    price_list = {
        'Economy': 10,
        'Premium': 18,
        'SUV': 25
    }
    # Check if the cab type is valid
    if cab_type not in price_list:
        print("Sorry, that cab type is not available.")
        return
    rate = price_list[cab_type]
    total = km * rate
    if 17 <= hour <= 20:
        total = total * 1.5
        surge = "Yes"
    else:
        surge = "No"
    print("---------- Price Receipt ----------")
    print(f"Cab Type    : {cab_type}")
    print(f"Distance    : {km} km")
    print(f"Base Rate   : Rs.{rate}/km")
    print(f"Surge Price : {surge}")
    print(f"Total Fare  : Rs.{total:.2f}")
    print("-----------------------------------")
km = float(input("Enter distance in km: "))
cab = input("Enter cab type (Economy / Premium / SUV): ")
hour = int(input("Enter current hour (0-23): "))
calc_fare(km, cab, hour)