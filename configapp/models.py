from django.db import models
from django.db import models


class Viloyat(models.Model):
    title = models.CharField(max_length=100)
    hokim = models.CharField(max_length=20)
    aholi_soni = models.IntegerField()

    def __str__(self):
        return self.title


class Tuman(models.Model):
    title = models.CharField(max_length=100)
    hokim = models.CharField(max_length=20)
    viloyat = models.ForeignKey(Viloyat, on_delete=models.CASCADE)
    aholi_soni = models.IntegerField()

    def __str__(self):
        return self.title


class Qishloq(models.Model):
    title = models.CharField(max_length=100)
    manzili = models.CharField(max_length=150)
    aholi_soni = models.IntegerField()
    mahalla_soni = models.IntegerField()
    tuman = models.ForeignKey(Tuman, on_delete=models.CASCADE)

    def __str__(self):
        return self.title