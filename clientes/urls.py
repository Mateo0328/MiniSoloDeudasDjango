from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_clientes, name='lista_clientes'),
    path('nuevo/', views.crear_cliente, name='crear_cliente'),
    path('editar/<int:id_cliente>/', views.editar_cliente, name='editar_cliente'),
    path('eliminar/<int:id_cliente>/',
         views.eliminar_cliente, name='eliminar_cliente'),
    path('prestamos/', views.lista_prestamos, name='lista_prestamos'),
    path('prestamos/nuevo/', views.crear_prestamo, name='crear_prestamo'),
    path(
        'prestamos/eliminar/<int:id_prestamo>/',
        views.eliminar_prestamo,
        name='eliminar_prestamo'
    ),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
