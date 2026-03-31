from django.urls import path
from . import views
urlpatterns = [
    path('', views.laboratory_list, name='laboratory_list'),
    path('<slug:slug>/', views.laboratory_detail, name='laboratory_detail'),
]
