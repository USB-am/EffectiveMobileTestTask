from django.db import models


class Manufacturer(models.Model):
    uuid = models.CharField(
        max_length=64,
        unique=True,
        primary_key=True)
    title = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Название организации',
        blank=True,
        null=False)

    def __str__(self):
        return self.title


class Guitar(models.Model):
    uuid = models.CharField(
        max_length=64,
        unique=True,
        primary_key=True)
    manufacturer = models.ForeignKey(
        Manufacturer,
        on_delete=models.PROTECT,
        verbose_name='Производитель',
        blank=True,
        null=False)
    model = models.CharField(
        max_length=64,
        verbose_name='Модель',
        blank=True,
        null=False)
    
    def __str__(self):
        return f'{self.manufacturer.title} {self.model}'
