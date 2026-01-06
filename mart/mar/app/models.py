from django.db import models

class Rubric(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Product(models.Model):
    title = models.CharField(max_length=100)
    price = models.IntegerField()
    text = models.TextField()
    rubric = models.ForeignKey(Rubric, on_delete=models.CASCADE)

    def __str__(self):
        return self.title