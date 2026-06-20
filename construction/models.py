from django.db import models


class ConstructionCompany(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Building(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    company = models.ForeignKey(ConstructionCompany, on_delete=models.CASCADE, related_name='buildings')

    def __str__(self):
        return self.name


class Comment(models.Model):
    building = models.ForeignKey(Building, on_delete=models.CASCADE, related_name='comments')
    author = models.CharField(max_length=200)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author} - {self.building.name}"
