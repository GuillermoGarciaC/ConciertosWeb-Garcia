from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_conciertos, name='lista_conciertos'),
]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_conciertos, name='lista_conciertos'),
    path('crear/', views.crear_concierto, name='crear_concierto'),
]
