from django.db import models

class Mail(models.Model):
    url = models.URLField(unique=True)
    words = models.JSONField(default=list)  # safe default



    def __str__(self):
        return self.url
