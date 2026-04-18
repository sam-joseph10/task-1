from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_claim),
    path('predict/<int:id>/', views.get_prediction),
]
