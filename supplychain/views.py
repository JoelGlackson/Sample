

# Create your views here.
from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Shipment
from .serializers import ShipmentSerializer


def dashboard(request):
    return render(request, 'supplychain/dashboard.html')


@api_view(['GET', 'POST'])
def shipments(request):

    if request.method == 'GET':

        data = Shipment.objects.all().order_by('-id')

        serializer = ShipmentSerializer(data, many=True)

        return Response(serializer.data)

    elif request.method == 'POST':

        serializer = ShipmentSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def shipment_detail(request, pk):

    shipment = get_object_or_404(Shipment, pk=pk)

    if request.method == 'GET':

        serializer = ShipmentSerializer(shipment)

        return Response(serializer.data)

    elif request.method == 'PUT':

        serializer = ShipmentSerializer(
            shipment,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    elif request.method == 'PATCH':

        serializer = ShipmentSerializer(
            shipment,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    elif request.method == 'DELETE':

        shipment.delete()

        return Response(
            {"message": "Shipment deleted successfully"}
        )