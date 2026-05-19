from django.db import models


# Parent Class
class Department(models.Model):
    name = models.CharField(max_length=50)
    marks=models.IntegerField()
    hod = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.name


# Child Classes
class Engineering(Department):
    eng_hod = models.CharField(max_length=50)


class Management(Department):
    manage_hod = models.CharField(max_length=50)


class Law(Department):
    law_hod = models.CharField(max_length=50)


class FireSafety(Department):
    fire_hod = models.CharField(max_length=50)
