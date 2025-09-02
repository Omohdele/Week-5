# Class: Transport
class Transport:
    def move(self):
        raise NotImplementedError("Subclass must implement this method")


# Car class
class Car(Transport):
    def move(self):
        print("🚗 Driving on the road...")


# Plane class
class Plane(Transport):
    def move(self):
        print("✈️ Flying in the sky...")


# Boat class
class Boat(Transport):
    def move(self):
        print("🚤 Sailing on the water...")

# Usage
vehicles = [Car(), Plane(), Boat()]

for obj in vehicles:
    obj.move()