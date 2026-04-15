from django.db import models

class Report(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.name


class DisasterReport(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    disaster_type = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name