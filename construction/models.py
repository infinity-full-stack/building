from django.db import models


class ConstructionCompany(models.Model):
    name = models.CharField(max_length=255)
    founded_year = models.PositiveIntegerField()
    address = models.CharField(max_length=500)
    phone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Building(models.Model):
    company = models.ForeignKey(ConstructionCompany, on_delete=models.CASCADE, related_name='buildings')
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=500)
    floors = models.PositiveIntegerField()
    built_year = models.PositiveIntegerField()
    area = models.FloatField()

    def __str__(self):
        return self.name


class Comment(models.Model):
    building = models.ForeignKey(Building, on_delete=models.CASCADE, related_name='comments')
    author = models.CharField(max_length=255)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author} - {self.building.name}"
