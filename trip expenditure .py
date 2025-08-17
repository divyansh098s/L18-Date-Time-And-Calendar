def hotel_cost(nights):
    return 140*nights   
def plane_ride_cost(city):
    if "Kolkata" == city:
        return 183
    elif "Bhubaneswar" == city:
        return 220
    elif "Delhi" == city:
        return 222
    elif "Mumbai " == city:
        return 475
def rental_car_cost(days) :
    if days >= 7 :
        return 40*days - 50
    elif days >= 3 :
        return 40*days - 20
    else :
        return 40*days
def trip_cost(city , days , spending_money ) :
    return rental_car_cost(days) + hotel_cost(days) + plane_ride_cost(city) + spending_money
print("Cost Of Car Rental : " , rental_car_cost(6))
print("Cost Of Plane Ride : " , plane_ride_cost("Mumbai"))
print("Cost Of Hotel Room : " , hotel_cost(7))
print("Total Cost Of The Trip : " , trip_cost("Mumbai",7,500))
print(trip_cost("Bhubaneswar",6,500))