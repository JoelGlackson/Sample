from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('api/shipments/', views.shipments, name='shipments'),

    path(
        'api/shipments/<int:pk>/',
        views.shipment_detail,
        name='shipment_detail'
    ),
]
