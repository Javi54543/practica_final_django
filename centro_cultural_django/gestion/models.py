from django.db import models
from django.core.exceptions import ValidationError


class Monitor(models.Model):
    nombre = models.CharField(max_length=120)
    especializacion = models.CharField(max_length=120)
    numero_actividades_asignadas = models.PositiveIntegerField(default=0)

    def actualizar_numero_actividades(self):
        self.numero_actividades_asignadas = self.actividades.count()
        self.save(update_fields=['numero_actividades_asignadas'])

    def __str__(self):
        return f'{self.nombre} - {self.especializacion}'


class UsuarioInscrito(models.Model):
    nombre = models.CharField(max_length=120)
    edad = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre


class ResponsableSala(models.Model):
    nombre = models.CharField(max_length=120)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre


class Sala(models.Model):
    nombre = models.CharField(max_length=120)
    capacidad = models.PositiveIntegerField()
    ubicacion = models.CharField(max_length=150)
    responsable = models.OneToOneField(
        ResponsableSala,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sala'
    )

    def __str__(self):
        return f'{self.nombre} ({self.ubicacion})'


class Actividad(models.Model):
    TIPOS = [
        ('danza', 'Danza'),
        ('musica', 'Música'),
        ('teatro', 'Teatro'),
        ('pintura', 'Pintura'),
        ('idiomas', 'Idiomas'),
        ('otros', 'Otros'),
    ]

    nombre = models.CharField(max_length=120)
    tipo = models.CharField(max_length=30, choices=TIPOS)
    horario = models.DateTimeField()
    descripcion = models.TextField()
    duracion = models.PositiveIntegerField(help_text='Duración en minutos')
    plazas_disponibles = models.PositiveIntegerField()
    monitor = models.ForeignKey(
        Monitor,
        on_delete=models.PROTECT,
        related_name='actividades'
    )
    sala_principal = models.ForeignKey(
        Sala,
        on_delete=models.PROTECT,
        related_name='actividades_principales'
    )
    salas_secundarias = models.ManyToManyField(
        Sala,
        blank=True,
        related_name='actividades_secundarias'
    )
    usuarios_inscritos = models.ManyToManyField(
        UsuarioInscrito,
        blank=True,
        related_name='actividades'
    )

    class Meta:
        ordering = ['horario']

    def __str__(self):
        return self.nombre

    def clean(self):
        if self.plazas_disponibles and self.sala_principal and self.plazas_disponibles > self.sala_principal.capacidad:
            raise ValidationError('Las plazas disponibles no pueden superar la capacidad de la sala principal.')

    @property
    def plazas_ocupadas(self):
        if self.pk:
            return self.usuarios_inscritos.count()
        return 0

    @property
    def plazas_libres(self):
        return max(self.plazas_disponibles - self.plazas_ocupadas, 0)
