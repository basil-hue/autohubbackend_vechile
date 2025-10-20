from django.db import models

# Create your models here.

class Vehicle(models.Model):


    title = models.CharField(max_length=100)

    running_km = models.IntegerField()

    year       = models.CharField(max_length=100)

    FUEL_OPTIONS=(
        ("petrol","petrol"),
        ("diesel","diesel"),
        ("ev","ev"),
        ("cng","cng"),
    )


    fuel_type  = models.CharField(max_length=100,choices=FUEL_OPTIONS,default="petrol")

    OWNER_OPTINS = (
        ("single_owner","single_owner"),
        ("second_owner","second_owner"),
        ("third_owner","third_owner"),
        ("other","other")
    )

    
    owner_type = models.CharField(max_length=100,choices=OWNER_OPTINS,default="single_owner")

    color = models.CharField(max_length=100)

    description  = models.TextField(null=True)

    brand = models.CharField(max_length=100)

    model  = models.CharField(max_length=100)

    location = models.CharField(max_length=100)

    price = models.IntegerField()

    CATEGORY_OPTIONS=(
        ("bike","bike"),
        ("car","car"),
        ("auto","auto"),
        ("traveler","traveler"),
        ("others","others")
    )

    category =models.CharField(max_length=100,choices=CATEGORY_OPTIONS,default="bike")


    def __str__(self):
        return self.title



    















    

