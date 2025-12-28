from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Perfume
from .serializers import PerfumeSerializer
from .filter import PerfumeFilter
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

class PerfumeViewSet(viewsets.ModelViewSet):
    queryset = Perfume.objects.all()
    serializer_class = PerfumeSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = PerfumeFilter

    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter("brand", openapi.IN_QUERY, "Filter by brand", type=openapi.TYPE_STRING),
            openapi.Parameter("price_min", openapi.IN_QUERY, "Minimum price filter", type=openapi.TYPE_INTEGER),
            openapi.Parameter("price_max", openapi.IN_QUERY, "Maximum price filter", type=openapi.TYPE_INTEGER),
        ]
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

@swagger_auto_schema(method="post",  request_body=PerfumeSerializer,  responses={201: PerfumeSerializer})

@api_view(['POST'])
def create_perfume(request):
    serializer = PerfumeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(method='get',  responses={200: PerfumeSerializer,  404: 'Not Found'})

@api_view(['GET'])
def perfume_detail(request, pk):
    perfume = get_object_or_404(Perfume, pk=pk)
    serializer = PerfumeSerializer(perfume)
    return Response(serializer.data)

@swagger_auto_schema(method='put',  operation_description="The perfume is update.",  request_body=PerfumeSerializer, responses={200: PerfumeSerializer})

@api_view(['PUT'])
def update_perfume(request, pk):
    perfume_item = get_object_or_404(Perfume, pk=pk)
    serializer = PerfumeSerializer(perfume_item, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(method='patch',  operation_description="The partially renews the perfume.",  request_body=PerfumeSerializer, responses={200: PerfumeSerializer})

@api_view(['PATCH'])
def partial_update_perfume(request, pk):
    perfumes = get_object_or_404(Perfume, pk=pk)
    serializer = PerfumeSerializer(perfumes, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(method='delete', operation_description="Delete the perfume.",  responses={204: "Deleted"})

@api_view(['DELETE'])
def delete_perfume(request, pk):
    perfume_item = get_object_or_404(Perfume, pk=pk)
    perfume_item.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@swagger_auto_schema(method='get',  operation_description="The latest perfume returns.",  responses={200: PerfumeSerializer})

@api_view(['GET'])
def perfume_latest(request):
    perfume_item = Perfume.objects.order_by('-created_at').first()
    if perfume_item:
        serializer = PerfumeSerializer(perfume_item)
        return Response(serializer.data)
    return Response({"detail":  "No perfume found."}, status=status.HTTP_404_NOT_FOUND)

@swagger_auto_schema(method='get',  operation_description="Returns the count number of perfumes.",  responses={200: openapi.Response("Count",  schema=openapi.Schema(type=openapi.TYPE_OBJECT,  properties={'count': openapi.Schema(type=openapi.TYPE_INTEGER)}))})

@api_view(['GET'])
def perfume_count(request):
    count = Perfume.objects.count()
    return Response({'count': count})

@swagger_auto_schema(method='delete',  operation_description='Delete the all perfumes.',  responses={204: "All perfumes deleted."})

@api_view(['DELETE'])
def delete_all_perfume(request):
    Perfume.objects.all().delete()
    return Response(status=status.HTTP_204_NO_CONTENT)