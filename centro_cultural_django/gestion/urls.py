from django.urls import path
from . import views

urlpatterns = [
    path('actividades/', views.actividad_list, name='actividad_list'),
    path('actividades/nueva/', views.actividad_create, name='actividad_create'),
    path('actividades/<int:pk>/', views.actividad_detail, name='actividad_detail'),
    path('actividades/<int:pk>/editar/', views.actividad_update, name='actividad_update'),
    path('actividades/<int:pk>/eliminar/', views.actividad_delete, name='actividad_delete'),
    path('actividades/<int:pk>/inscripciones/', views.inscripciones_list, name='inscripciones_list'),
    path('actividades/<int:pk>/inscribir/', views.inscribir_usuario, name='inscribir_usuario'),
    path('actividades/<int:pk>/inscripciones/<int:usuario_id>/eliminar/', views.cancelar_inscripcion, name='cancelar_inscripcion'),

    path('usuarios/', views.usuario_list, name='usuario_list'),
    path('usuarios/nuevo/', views.usuario_create, name='usuario_create'),
    path('usuarios/<int:pk>/', views.usuario_detail, name='usuario_detail'),
    path('usuarios/<int:pk>/editar/', views.usuario_update, name='usuario_update'),
    path('usuarios/<int:pk>/eliminar/', views.usuario_delete, name='usuario_delete'),

    path('monitores/', views.monitor_list, name='monitor_list'),
    path('monitores/nuevo/', views.monitor_create, name='monitor_create'),
    path('monitores/<int:pk>/', views.monitor_detail, name='monitor_detail'),
    path('monitores/<int:pk>/editar/', views.monitor_update, name='monitor_update'),
    path('monitores/<int:pk>/eliminar/', views.monitor_delete, name='monitor_delete'),

    path('salas/', views.sala_list, name='sala_list'),
    path('salas/nueva/', views.sala_create, name='sala_create'),
    path('salas/<int:pk>/', views.sala_detail, name='sala_detail'),
    path('salas/<int:pk>/editar/', views.sala_update, name='sala_update'),
    path('salas/<int:pk>/eliminar/', views.sala_delete, name='sala_delete'),

    path('responsables/nuevo/', views.responsable_create, name='responsable_create'),
]
