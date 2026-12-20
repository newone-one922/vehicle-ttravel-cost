class Vehicle:
    def fuel_type(self):
        pass
    def average_speed(self):
        pass
    def travel_cost(self, distance):
        pass
    def travel_time(self, distance):
        return distance / self.average_speed()
class Bike(Vehicle):
    def fuel_type(self): return "Petrol"
    def average_speed(self): return 60
    def travel_cost(self, distance): return distance * 2
class Car(Vehicle):
    def fuel_type(self): return "Petrol"
    def average_speed(self): return 80
    def travel_cost(self, distance): return distance * 5
class Aeroplane(Vehicle):
    def fuel_type(self): return "Aviation fuel"
    def average_speed(self): return 700
    def travel_cost(self, distance): return distance * 10
distance = 280
vehicles = [Bike(), Car(), Aeroplane()]
for v in vehicles:
    print(type(v).__name__)
    print("Fuel:", v.fuel_type())
    print("Cost (assumed rate): Rs.", v.travel_cost(distance))
    print("Travel time (hours):", round(v.travel_time(distance), 2))
    print()