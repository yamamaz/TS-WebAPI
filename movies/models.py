from django.db import models

# Create your models here.
class Movie(models.Model):
    title = models.CharField()
    genres = models.CharField()
    summary = models.CharField()
    source_url = models.CharField()
    year = models.CharField()
    def __str__(self):
        return self.title