from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'


    def validate_name(self, value):
        data = Student.objects.filter(name=value)
        if data.exists():
            raise serializers.ValidationError("Name already exists.")
        return value   # ✅ must return value

    def validate_phone(self, value):
        data = Student.objects.filter(phone=value)
        if data.exists():
            raise serializers.ValidationError("Phone already exists.")
        if not value.startswith("+91"):
            raise serializers.ValidationError("Phone number must start with +91")
        return value   # ✅ must return value