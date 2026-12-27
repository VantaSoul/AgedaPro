from django.contrib import admin

# Register your models here.
from .models import Appointment, Client, Professional, Service

admin.site.register(Service)
admin.site.register(Client)
admin.site.register(Professional)
admin.site.register(Appointment)