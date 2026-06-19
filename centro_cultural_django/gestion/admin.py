from django.contrib import admin
from .models import Actividad, UsuarioInscrito, Monitor, Sala, ResponsableSala


@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'horario', 'monitor', 'sala_principal', 'plazas_disponibles')
    list_filter = ('tipo', 'monitor', 'sala_principal')
    search_fields = ('nombre', 'descripcion')
    filter_horizontal = ('salas_secundarias', 'usuarios_inscritos')


admin.site.register(UsuarioInscrito)
admin.site.register(Monitor)
admin.site.register(Sala)
admin.site.register(ResponsableSala)
