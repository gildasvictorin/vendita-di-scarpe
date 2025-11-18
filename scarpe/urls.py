from django.urls import path
from . import views


urlpatterns = [
    path('', views.scarpe),
    path('contattaci', views.contattaci),
    path('acquista', views.acquista),
]