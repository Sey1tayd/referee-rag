from django.urls import path

from . import views

app_name = "web"

urlpatterns = [
    path("", views.index, name="index"),
    path("durum/", views.status, name="status"),
    path("gecmis/", views.history, name="history"),
    path("gecmis/<int:pk>/", views.history_detail, name="history_detail"),
]
