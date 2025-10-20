


from django.urls import  path
from api import views

urlpatterns=[

     path("vehicles/",views.VehicleListCreateview.as_view()),
     path("vehicles/<int:pk>/",views.VehicleRetrieveUpdateDestroyView.as_view()),

]