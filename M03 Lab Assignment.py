class Vehicle:
    pass

kind_of_vehicle = Vehicle()
kind_of_vehicle.type = "car"


class Automobile(Vehicle):
    pass

additional_child_attributes = Automobile() #stopped at point #3
additional_child_attributes.year = 2026
additional_child_attributes.make  = "hyundai"
additional_child_attributes.model = "sonata"
additional_child_attributes.doors= 4
additional_child_attributes.roof_type = "solid"

print(Automobile.kind_of_vehicle.car)

user_input_car_type = input("What kind of car do you own?")