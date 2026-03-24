from django.urls import path
from . import views

app_name="info_app"

urlpatterns = [
    path("add_info",views.add_information,name="add_info"),
    path("show_info",views.show_information,name="show_info")
]