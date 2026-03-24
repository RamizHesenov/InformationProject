from django.db import models

class Infodb(models.Model):
    name=models.CharField(max_length=50)
    yourinfo=models.CharField(max_length=300)

    def __str__(self):
        return f"name:{self.name} yourinfo:{self.yourinfo}"

