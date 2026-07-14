from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegistrationSerializer

class RegisterView(APIView):
    permission_classes = [AllowAny]
    throttle_scope = "anon"
    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = serializer.save()
        refresh = RefreshToken.for_user(result["user"])
        return Response({"success": True, "data": {"tenant": result["tenant"].slug, "access": str(refresh.access_token), "refresh": str(refresh)}}, status=status.HTTP_201_CREATED)
