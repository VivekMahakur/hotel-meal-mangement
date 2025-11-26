from django.db import models
from django.contrib.auth.models import User

class Guest(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    room_number = models.CharField(max_length=10)
    total_meals = models.IntegerField(default=60)
    meals_used = models.IntegerField(default=0)
    meals_cancelled = models.IntegerField(default=0)
    join_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.user.username


class MealRecord(models.Model):
    SERVICE_CHOICES = [
        ('Dining', 'Dining In'),
        ('Parcel', 'Parcel'),
        ('Cancelled', 'Cancelled'),
    ]

    guest = models.ForeignKey(Guest, on_delete=models.CASCADE)
    date = models.DateField()
    meal_number = models.IntegerField()  # 1,2,3,...
    service = models.CharField(max_length=20, choices=SERVICE_CHOICES)

    def __str__(self):
        return f"{self.guest.user.username} - Meal {self.meal_number} on {self.date}"
