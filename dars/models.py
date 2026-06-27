from django.db import models


class Meva(models.Model):
    nomi = models.CharField(max_length=100)
    narxi = models.IntegerField()
    haqida = models.TextField()
    yaratilgan_vaqt = models.DateTimeField()
    sotilgan_vaqt = models.TimeField()
    mavjudmi = models.BooleanField()
    soni = models.FloatField()

    def __str__(self):
        return self.nomi


class Telefon(models.Model):
    model = models.CharField(max_length=100)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    soni = models.IntegerField()
    yaratilgan_vaqt = models.DateTimeField()

    def __str__(self):
        return self.model


class Komputer(models.Model):
    model = models.CharField(max_length=100)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    soni = models.IntegerField()
    yaratilgan_vaqt = models.DateTimeField()

    def __str__(self):
        return self.model


class SmartSoat(models.Model):
    model = models.CharField(max_length=100)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    soni = models.IntegerField()
    yaratilgan_vaqt = models.DateTimeField()

    def __str__(self):
        return self.model
