from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
from .models import Actividad, UsuarioInscrito, Monitor, Sala, ResponsableSala
from .forms import ActividadForm, UsuarioInscritoForm, MonitorForm, SalaForm, ResponsableSalaForm, InscripcionForm


def inicio(request):
    return render(request, 'gestion/inicio.html', {
        'total_actividades': Actividad.objects.count(),
        'total_usuarios': UsuarioInscrito.objects.count(),
        'total_monitores': Monitor.objects.count(),
        'total_salas': Sala.objects.count(),
    })


def actividad_list(request):
    actividades = Actividad.objects.select_related('monitor', 'sala_principal').all()
    tipo = request.GET.get('tipo')
    monitor = request.GET.get('monitor')
    if tipo:
        actividades = actividades.filter(tipo=tipo)
    if monitor:
        actividades = actividades.filter(monitor_id=monitor)
    return render(request, 'gestion/actividad_list.html', {
        'actividades': actividades,
        'tipos': Actividad.TIPOS,
        'monitores': Monitor.objects.all(),
    })


def actividad_detail(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    return render(request, 'gestion/actividad_detail.html', {'actividad': actividad})


def actividad_create(request):
    form = ActividadForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        actividad = form.save()
        actividad.monitor.actualizar_numero_actividades()
        messages.success(request, 'Actividad creada correctamente.')
        return redirect('actividad_detail', pk=actividad.pk)
    return render(request, 'gestion/formulario.html', {'form': form, 'titulo': 'Nueva actividad'})


def actividad_update(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    monitor_anterior = actividad.monitor
    form = ActividadForm(request.POST or None, instance=actividad)
    if request.method == 'POST' and form.is_valid():
        actividad = form.save()
        monitor_anterior.actualizar_numero_actividades()
        actividad.monitor.actualizar_numero_actividades()
        messages.success(request, 'Actividad actualizada correctamente.')
        return redirect('actividad_detail', pk=actividad.pk)
    return render(request, 'gestion/formulario.html', {'form': form, 'titulo': 'Editar actividad'})


def actividad_delete(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    if request.method == 'POST':
        monitor = actividad.monitor
        actividad.delete()
        monitor.actualizar_numero_actividades()
        messages.success(request, 'Actividad eliminada correctamente.')
        return redirect('actividad_list')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': actividad, 'tipo': 'actividad'})


def inscripciones_list(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    return render(request, 'gestion/inscripciones_list.html', {'actividad': actividad})


def inscribir_usuario(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    form = InscripcionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        usuario = form.cleaned_data['usuario']
        if actividad.usuarios_inscritos.filter(pk=usuario.pk).exists():
            messages.warning(request, 'El usuario ya está inscrito en esta actividad.')
        elif actividad.plazas_libres <= 0:
            messages.error(request, 'No quedan plazas disponibles en esta actividad.')
        else:
            actividad.usuarios_inscritos.add(usuario)
            messages.success(request, 'Usuario inscrito correctamente.')
        return redirect('inscripciones_list', pk=actividad.pk)
    return render(request, 'gestion/formulario.html', {'form': form, 'titulo': f'Inscribir usuario en {actividad.nombre}'})


def cancelar_inscripcion(request, pk, usuario_id):
    actividad = get_object_or_404(Actividad, pk=pk)
    usuario = get_object_or_404(UsuarioInscrito, pk=usuario_id)
    actividad.usuarios_inscritos.remove(usuario)
    messages.success(request, 'Inscripción cancelada correctamente.')
    return redirect('inscripciones_list', pk=actividad.pk)


def usuario_list(request):
    usuarios = UsuarioInscrito.objects.all()
    actividad_id = request.GET.get('actividad')
    if actividad_id:
        usuarios = usuarios.filter(actividades__id=actividad_id)
    return render(request, 'gestion/usuario_list.html', {
        'usuarios': usuarios,
        'actividades': Actividad.objects.all(),
    })


def usuario_detail(request, pk):
    usuario = get_object_or_404(UsuarioInscrito, pk=pk)
    return render(request, 'gestion/usuario_detail.html', {'usuario': usuario})


def usuario_create(request):
    form = UsuarioInscritoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        usuario = form.save()
        messages.success(request, 'Usuario creado correctamente.')
        return redirect('usuario_detail', pk=usuario.pk)
    return render(request, 'gestion/formulario.html', {'form': form, 'titulo': 'Nuevo usuario'})


def usuario_update(request, pk):
    usuario = get_object_or_404(UsuarioInscrito, pk=pk)
    form = UsuarioInscritoForm(request.POST or None, instance=usuario)
    if request.method == 'POST' and form.is_valid():
        usuario = form.save()
        messages.success(request, 'Usuario actualizado correctamente.')
        return redirect('usuario_detail', pk=usuario.pk)
    return render(request, 'gestion/formulario.html', {'form': form, 'titulo': 'Editar usuario'})


def usuario_delete(request, pk):
    usuario = get_object_or_404(UsuarioInscrito, pk=pk)
    if request.method == 'POST':
        usuario.delete()
        messages.success(request, 'Usuario eliminado correctamente.')
        return redirect('usuario_list')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': usuario, 'tipo': 'usuario'})


def monitor_list(request):
    return render(request, 'gestion/monitor_list.html', {'monitores': Monitor.objects.all()})


def monitor_detail(request, pk):
    monitor = get_object_or_404(Monitor, pk=pk)
    return render(request, 'gestion/monitor_detail.html', {'monitor': monitor})


def monitor_create(request):
    form = MonitorForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        monitor = form.save()
        messages.success(request, 'Monitor creado correctamente.')
        return redirect('monitor_detail', pk=monitor.pk)
    return render(request, 'gestion/formulario.html', {'form': form, 'titulo': 'Nuevo monitor'})


def monitor_update(request, pk):
    monitor = get_object_or_404(Monitor, pk=pk)
    form = MonitorForm(request.POST or None, instance=monitor)
    if request.method == 'POST' and form.is_valid():
        monitor = form.save()
        messages.success(request, 'Monitor actualizado correctamente.')
        return redirect('monitor_detail', pk=monitor.pk)
    return render(request, 'gestion/formulario.html', {'form': form, 'titulo': 'Editar monitor'})


def monitor_delete(request, pk):
    monitor = get_object_or_404(Monitor, pk=pk)
    if request.method == 'POST':
        monitor.delete()
        messages.success(request, 'Monitor eliminado correctamente.')
        return redirect('monitor_list')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': monitor, 'tipo': 'monitor'})


def sala_list(request):
    return render(request, 'gestion/sala_list.html', {'salas': Sala.objects.select_related('responsable').all()})


def sala_detail(request, pk):
    sala = get_object_or_404(Sala, pk=pk)
    return render(request, 'gestion/sala_detail.html', {'sala': sala})


def sala_create(request):
    form = SalaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        sala = form.save()
        messages.success(request, 'Sala creada correctamente.')
        return redirect('sala_detail', pk=sala.pk)
    return render(request, 'gestion/formulario.html', {'form': form, 'titulo': 'Nueva sala'})


def sala_update(request, pk):
    sala = get_object_or_404(Sala, pk=pk)
    form = SalaForm(request.POST or None, instance=sala)
    if request.method == 'POST' and form.is_valid():
        sala = form.save()
        messages.success(request, 'Sala actualizada correctamente.')
        return redirect('sala_detail', pk=sala.pk)
    return render(request, 'gestion/formulario.html', {'form': form, 'titulo': 'Editar sala'})


def sala_delete(request, pk):
    sala = get_object_or_404(Sala, pk=pk)
    if request.method == 'POST':
        sala.delete()
        messages.success(request, 'Sala eliminada correctamente.')
        return redirect('sala_list')
    return render(request, 'gestion/confirmar_eliminar.html', {'objeto': sala, 'tipo': 'sala'})


def responsable_create(request):
    form = ResponsableSalaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Responsable creado correctamente.')
        return redirect('sala_list')
    return render(request, 'gestion/formulario.html', {'form': form, 'titulo': 'Nuevo responsable de sala'})
