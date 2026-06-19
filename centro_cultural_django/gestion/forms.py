from django import forms
from .models import Actividad, UsuarioInscrito, Monitor, Sala, ResponsableSala


class ActividadForm(forms.ModelForm):
    class Meta:
        model = Actividad
        fields = [
            'nombre', 'tipo', 'horario', 'descripcion', 'duracion',
            'plazas_disponibles', 'monitor', 'sala_principal', 'salas_secundarias'
        ]
        widgets = {
            'horario': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'descripcion': forms.Textarea(attrs={'rows': 4}),
        }

    def clean(self):
        cleaned = super().clean()
        principal = cleaned.get('sala_principal')
        secundarias = cleaned.get('salas_secundarias')
        if principal and secundarias and principal in secundarias:
            self.add_error('salas_secundarias', 'La sala principal no debe repetirse como sala secundaria.')
        return cleaned


class UsuarioInscritoForm(forms.ModelForm):
    class Meta:
        model = UsuarioInscrito
        fields = ['nombre', 'edad', 'email', 'telefono']


class MonitorForm(forms.ModelForm):
    class Meta:
        model = Monitor
        fields = ['nombre', 'especializacion']


class ResponsableSalaForm(forms.ModelForm):
    class Meta:
        model = ResponsableSala
        fields = ['nombre', 'email', 'telefono']


class SalaForm(forms.ModelForm):
    class Meta:
        model = Sala
        fields = ['nombre', 'capacidad', 'ubicacion', 'responsable']


class InscripcionForm(forms.Form):
    usuario = forms.ModelChoiceField(
        queryset=UsuarioInscrito.objects.all(),
        label='Usuario inscrito'
    )
