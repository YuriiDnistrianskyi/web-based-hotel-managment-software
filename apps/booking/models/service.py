from django.db import models


class Service(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField()
    price = models.IntegerField()
    bonus = models.PositiveIntegerField(null=True, blank=True)

    @staticmethod
    def factory(**validation_data):
        return Service.objects.create(
            **validation_data
        )

    def __str__(self):
        return self.title
