from django.db import connection
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class TenantTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # Guardamos el esquema actual dentro del payload del JWT
        token['tenant_schema'] = connection.schema_name
        return token
