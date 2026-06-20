from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import ConstructionCompany, Building, Comment
from .serializers import ConstructionCompanySerializer, BuildingSerializer, CommentSerializer


class ConstructionCompanyListCreateView(ListCreateAPIView):
    queryset = ConstructionCompany.objects.all()
    serializer_class = ConstructionCompanySerializer


class ConstructionCompanyDetailView(RetrieveUpdateDestroyAPIView):
    queryset = ConstructionCompany.objects.all()
    serializer_class = ConstructionCompanySerializer


class BuildingListCreateView(ListCreateAPIView):
    serializer_class = BuildingSerializer

    def get_queryset(self):
        queryset = Building.objects.all()
        company_id = self.request.query_params.get('company_id')
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')
        if company_id:
            queryset = queryset.filter(company_id=company_id)
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        return queryset


class BuildingDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer


class CommentListCreateView(ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer


class CommentDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
