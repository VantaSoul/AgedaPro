from rest_framework import serializers
from .models import Appointment, Client, Professional, Service


class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ["id", "name", "phone", "is_active"]


class ServiceSerializer(serializers.ModelSerializer):
    base_price_brl = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Service
        fields = "__all__"

    def get_base_price_brl(self, obj):
        if obj.base_price is None:
            return None
        formatted = (
            f"{obj.base_price:,.2f}"
            .replace(",", "X")
            .replace(".", ",")
            .replace("X", ".")
        )
        return f"R$ {formatted}"


class ProfessionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Professional
        fields = "__all__"


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = "__all__"      

