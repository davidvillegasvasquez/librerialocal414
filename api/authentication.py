# api/authentication.py
from django.db import connection
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken

class TenantJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        token_schema = validated_token.get('tenant_schema')
        current_schema = connection.schema_name

        # Si el esquema del token no coincide con el esquema de la URL actual, rechazamos
        if not token_schema or token_schema != current_schema:
            raise InvalidToken("El token no pertenece a este tenant.")

        return super().get_user(validated_token)
