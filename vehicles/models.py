from django.db import models

class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    price = models.FloatField()

    def __str__(self):
        return f"{self.brand} ({self.id})"

    def vehicle_info(self):
        return f"{self.brand} costs {int(self.price)}"


class Car(Vehicle):
    doors = models.IntegerField()

    def vehicle_info(self):
        return f"{self.brand} Car with {self.doors} doors costs {int(self.price)}"


class Motorcycle(Vehicle):
    helmet_included = models.BooleanField(default=False)
    def vehicle_info(self):
        """
        This method also OVERRIDES the parent's method to provide
        a custom output for a Motorcycle.
        """
        return f"{self.brand} Motorcycle costs {int(self.price)}"
