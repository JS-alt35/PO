from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('funciones/', views.funciones, name='funciones'),
    path('asientos/<int:funcion_id>/', views.asientos, name='asientos'),
    path('comentarios/', views.comentarios, name='comentarios'),
    path('confirmacion/', views.confirmacion, name='confirmacion'),
    path('login/', views.login_view, name='login'),
    path('registro/', views.registro_view, name='registro'),
    path('admin-panel/', views.admin_panel, name='admin_panel'),
]
