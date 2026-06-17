from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import ConstructionCompany, Building
from .serializers import ConstructionCompanySerializer, BuildingSerializer

class ConstructionCompanyApiView(APIView):
    def get(self, request, pk=None):
        if pk:
            company = get_object_or_404(ConstructionCompany, pk=pk)
            return Response(ConstructionCompanySerializer(company).data)
        companies = ConstructionCompany.objects.all()
        return Response(ConstructionCompanySerializer(companies, many=True).data)

    def post(self, request):
        serializer = ConstructionCompanySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        company = ConstructionCompany.objects.create(**serializer.validated_data)
        return Response(ConstructionCompanySerializer(company).data, status=status.HTTP_201_CREATED)

    def put(self, request, pk):
        company = get_object_or_404(ConstructionCompany, pk=pk)
        serializer = ConstructionCompanySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        company.name = serializer.validated_data.get("name", company.name)
        company.save()
        return Response(ConstructionCompanySerializer(company).data)

    def delete(self, request, pk):
        company = get_object_or_404(ConstructionCompany, pk=pk)
        company.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class BuildingApiView(APIView):
    def get(self, request, pk=None):
        if pk:
            building = get_object_or_404(Building, pk=pk)
            return Response(BuildingSerializer(building).data)
        buildings = Building.objects.all()
        return Response(BuildingSerializer(buildings, many=True).data)

    def post(self, request):
        serializer = BuildingSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        building = Building.objects.create(**serializer.validated_data)
        return Response(BuildingSerializer(building).data, status=status.HTTP_201_CREATED)

    def put(self, request, pk):
        building = get_object_or_404(Building, pk=pk)
        serializer = BuildingSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        building.name = serializer.validated_data.get("name", building.name)
        building.address = serializer.validated_data.get("address", building.address)
        building.company_id = serializer.validated_data.get("company_id", building.company_id)
        building.save()
        return Response(BuildingSerializer(building).data)

    def delete(self, request, pk):
        building = get_object_or_404(Building, pk=pk)
        building.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

