from rest_framework.response import Response
from rest_framework.decorators import APIView
from .models import allowedusers
from .serializers import AllowedUsersSerializer

class allowedusersView(APIView):
    def get(self, request):
        allowed_users = allowedusers.objects.all()
        serializer = AllowedUsersSerializer(allowed_users, many=True)
        return Response(serializer.data)