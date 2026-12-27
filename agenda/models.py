from django.db import models
from django.core.validators import RegexValidator
from django.core.validators import RegexValidator
from django.db import models

phone_validator = RegexValidator(
    regex=r"^\d{11}$",
    message="O telefone deve conter exatamente 11 dígitos numéricos (DDD + número).",
)


class Service(models.Model):
    servico = models.CharField(max_length=120)
    duration_minutes = models.PositiveIntegerField()
    base_price = models.DecimalField(max_digits=8, decimal_places=2)
    def __str__(self):
     return self.servico


class Client(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=11, blank=True, validators=[phone_validator],)
    def __str__(self):
     return self.name
    is_active = models.BooleanField(default=True)


class Professional(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    is_active = models.BooleanField(default=True)
    def __str__(self):
     return self.name


class Appointment(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    professional = models.ForeignKey(Professional, on_delete=models.PROTECT)
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    start_at = models.DateTimeField()
    notes = models.TextField(blank=True)
    def __str__(self):
     return f"{self.client}-{self.service} ({self.start_at})"