from django.db import models


class Developer(models.Model):
    name = models.CharField(
        max_length=100,
    )
    def __str__(self):
        return f"{self.name}"

class Game(models.Model):
    title = models.CharField(
        max_length=100,
    )
    developer = models.ForeignKey(
        Developer,
        on_delete=models.CASCADE,
    )
    release_year = models.PositiveIntegerField()
    platforms = models.JSONField()
    availability = models.BooleanField(default=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} ({self.release_year})"