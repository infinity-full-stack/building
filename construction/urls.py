from django.urls import path
from .views import (
    ConstructionCompanyListCreateView,
    ConstructionCompanyDetailView,
    BuildingListCreateView,
    BuildingDetailView,
    CommentListCreateView,
    CommentDetailView,
)

urlpatterns = [
    path('companies/', ConstructionCompanyListCreateView.as_view()),
    path('companies/<int:pk>/', ConstructionCompanyDetailView.as_view()),
    path('buildings/', BuildingListCreateView.as_view()),
    path('buildings/<int:pk>/', BuildingDetailView.as_view()),
    path('comments/', CommentListCreateView.as_view()),
    path('comments/<int:pk>/', CommentDetailView.as_view()),
]
