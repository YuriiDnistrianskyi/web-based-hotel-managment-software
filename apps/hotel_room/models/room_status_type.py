from django.db import models


class RoomStatusType(models.Model):
    """
        id int [primary key, increment]
        title varchar [not null]
    """

    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title
