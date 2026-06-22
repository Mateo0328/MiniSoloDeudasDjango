from django.shortcuts import render, redirect, get_object_or_404
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from .models import Cliente, Trazabilidad
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import Group
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_POST

def es_administrador(usuario):

    if getattr(usuario, 'is_superuser', False) or getattr(usuario, 'is_staff', False):
        return True

    return usuario.groups.filter(
        name='Administrador'
    ).exists()


def registrar_trazabilidad(accion, tabla_afectada):
    Trazabilidad.objects.create(
        usuario='Administrador',
        accion=accion,
        tabla_afectada=tabla_afectada,
        fecha_evento='2026-06-22 00:00:00'
    )

@login_required
def lista_clientes(request):
    clientes = Cliente.objects.all().order_by('nombre')

    return render(
        request,
        'clientes/index.html',
        {
            'clientes': clientes
        }
    )

@login_required
def crear_cliente(request):

    if not es_administrador(request.user):
        return HttpResponseForbidden(
            "No tiene permisos para realizar esta acción."
        )

    if request.method == 'POST':

        cedula = request.POST.get('cedula')
        nombre = request.POST.get('nombre')
        correo = request.POST.get('correo')
        telefono = request.POST.get('telefono')
        direccion = request.POST.get('direccion')

        try:

            RegexValidator(
                regex=r'^\d{6,12}$',
                message='La cédula debe tener entre 6 y 12 números'
            )(cedula)

            RegexValidator(
                regex=r'^[A-Za-zÁÉÍÓÚáéíóúÑñ ]+$',
                message='El nombre solo puede contener letras'
            )(nombre)

            RegexValidator(
                regex=r'^\d{10}$',
                message='El teléfono debe tener 10 dígitos'
            )(telefono)

            Cliente.objects.create(
                cedula=cedula,
                nombre=nombre,
                correo=correo,
                telefono=telefono,
                direccion=direccion,
                estado='activo'
            )

            registrar_trazabilidad('Creó un cliente', 'clientes')

            return redirect('lista_clientes')

        except ValidationError as e:

            return render(
                request,
                'clientes/create.html',
                {
                    'error': e.message
                }
            )

    return render(request, 'clientes/create.html')
@login_required
def editar_cliente(request, id_cliente):

    cliente = get_object_or_404(Cliente, id_cliente=id_cliente)
    
    if not es_administrador(request.user):
        return HttpResponseForbidden(
            "No tiene permisos para realizar esta acción."
        )


    if request.method == 'POST':

        cliente.cedula = request.POST.get('cedula')
        cliente.nombre = request.POST.get('nombre')
        cliente.correo = request.POST.get('correo')
        cliente.telefono = request.POST.get('telefono')
        cliente.direccion = request.POST.get('direccion')

        cliente.save()

        registrar_trazabilidad('Actualizó un cliente', 'clientes')

        return redirect('lista_clientes')

    return render(
        request,
        'clientes/edit.html',
        {
            'cliente': cliente
        }
    )

@login_required
def eliminar_cliente(request, id_cliente):

    cliente = get_object_or_404(Cliente, id_cliente=id_cliente)
    
    if not es_administrador(request.user):
        return HttpResponseForbidden(
            "No tiene permisos para realizar esta acción."
        )

    if request.method == 'POST':

        registrar_trazabilidad('Eliminó un cliente', 'clientes')

        cliente.delete()

    return redirect('lista_clientes')

from .models import Prestamo
@login_required
def lista_prestamos(request):

    prestamos = Prestamo.objects.select_related('id_cliente').all()

    return render(
        request,
        'prestamos/index.html',
        {
            'prestamos': prestamos
        }
    )
@login_required
def crear_prestamo(request):

    clientes = Cliente.objects.all()
    
    if not es_administrador(request.user):
        return HttpResponseForbidden(
            "No tiene permisos para realizar esta acción."
        )

    if request.method == 'POST':

        cliente = get_object_or_404(Cliente, id_cliente=request.POST.get('id_cliente'))

        Prestamo.objects.create(
            id_cliente=cliente,
            monto_total=request.POST.get('monto_total'),
            tasa_interes=request.POST.get('tasa_interes'),
            fecha_inicio=request.POST.get('fecha_inicio'),
            fecha_vencimiento=request.POST.get('fecha_vencimiento'),
            estado='activo',
            observaciones=request.POST.get('observaciones')
        )

        registrar_trazabilidad('Creó un préstamo', 'prestamos')

        return redirect('lista_prestamos')

    return render(
        request,
        'prestamos/create.html',
        {
            'clientes': clientes
        }
    )

@login_required
def eliminar_prestamo(request, id_prestamo):

    prestamo = get_object_or_404(
        Prestamo,
        id_prestamo=id_prestamo
    )

    if not es_administrador(request.user):
        return HttpResponseForbidden(
            "No tiene permisos para realizar esta acción."
        )

    if request.method == 'POST':

        registrar_trazabilidad('Eliminó un préstamo', 'prestamos')

        prestamo.delete()

    return redirect('lista_prestamos')

def login_view(request):

    mensaje = ''
    next_url = request.GET.get('next') or request.POST.get('next') or '/clientes/'

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect(next_url)

        mensaje = 'Usuario o contraseña incorrectos'

    return render(
        request,
        'login.html',
        {
            'mensaje': mensaje,
            'next': next_url
        }
    )


@require_POST
def logout_view(request):

    logout(request)

    return redirect('/clientes/login/')
