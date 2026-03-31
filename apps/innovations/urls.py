from django.urls import path
from . import views
urlpatterns = [
    path('', views.innovation_list, name='innovation_list'),
    path('<slug:slug>/', views.innovation_detail, name='innovation_detail'),
]
