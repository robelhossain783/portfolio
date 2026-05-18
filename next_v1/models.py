from django.db import models

class PersonInfo(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    mobile = models.CharField(max_length=20)
    nid_number = models.CharField(max_length=50)
    address = models.TextField()
    email = models.EmailField()

    def __str__(self):
        return self.name