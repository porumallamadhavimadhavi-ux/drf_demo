from rest_framework import serializers
from rest_framework.response import Response


from .models import UserModel

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserModel
        fields='__all__'


    def validate_email(self,value):
        """

        :param value:
        :return:
        """
        data=UserModel.objects.filter(email=value)
        if data.exists():
            return Response({"message":"user with the given email is already exists"})
        return value

