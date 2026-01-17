from django.db import models

class Route(models.Model):
    source_city = models.CharField(max_length=100)
    destination_city = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.source_city} → {self.destination_city}"


class Bus(models.Model):
    BUS_TYPE_CHOICES = [
        ("AC", "AC"),
        ("NON_AC", "Non AC"),
    ]

    name = models.CharField(max_length=100)
    number = models.CharField(max_length=50, unique=True)
    bus_type = models.CharField(max_length=10, choices=BUS_TYPE_CHOICES)
    total_seats = models.PositiveIntegerField(default=40)
    seat_layout = models.CharField(max_length=20, default="1+2")
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    ticket_price = models.DecimalField(max_digits=8, decimal_places=2, default=550)

    def __str__(self):
        return f"{self.name} ({self.number})"


class Trip(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    journey_date = models.DateField()
    departure_time = models.TimeField()
    arrival_time = models.TimeField()

    class Meta:
        unique_together = ("bus", "journey_date", "departure_time")

    def __str__(self):
        return f"{self.bus.name} - {self.journey_date}"
