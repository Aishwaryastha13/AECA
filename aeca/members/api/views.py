from rest_framework.generics import (ListAPIView, CreateAPIView)
from rest_framework.views import APIView 
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from aeca.members.models import membershipform
from members.api.serializer import membershipformSerializer
from aeca.core.pagination import CustomPagination, CustomCursorPagination
from rest_framework.response import Response
from rest_framework import status
from django.views.decorators.csrf import csrf_exempt

class membershipformListAPIView(ListAPIView):
    serializer_class = membershipformSerializer
    pagination_class = CustomPagination
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ["first_name", "last_name", "slug", "membership_type"]
    search_fields = ["first_name", "last_name", "email", "slug", "business_name", "reference_name"]

    def get_queryset(self):
        return membershipform.objects.all()
    
    
class registrationformAPIView(APIView):
    serializer_class = membershipformSerializer

    def get(self, request, *args, **kwargs):
        memberships = membershipform.objects.all()
        serializer = membershipformSerializer(memberships, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        serializer = membershipformSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Data saved successfully'}, status=status.HTTP_201_CREATED)
        
        return Response({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
