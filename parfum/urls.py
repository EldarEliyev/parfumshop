from django.urls import path 
from.views import perfume_list, create_perfume, update_perfume, delete_perfume

urlpatterns = [
    path("perfume_list/",  perfume_list, name="perfume_list"),
    path("create_perfume/", create_perfume, name="create_perfume"),
    path("update/<int:pk>/",  update_perfume, name="update_perfume"),
    path("delete/<int:pk>/",  delete_perfume,  name="delete_perfume"),
]