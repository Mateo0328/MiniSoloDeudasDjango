from django.shortcuts import render, redirect, get_object_or_404
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from .models import Cliente, Trazabilidad
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import Group
from django.http import HttpResponseForbidden

def es_administrador(usuario):

    if getattr(usuario, 'is_superuser', False) or getattr(usuario, 'is_staff', False):
        return True

    return usuario.groups.filter(
        name='Administrador'
    ).exists()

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

            Trazabilidad.objects.create(
                usuario='Administrador',
                accion='Creó un cliente',
                tabla_afectada='clientes',
                fecha_evento='2026-06-21 23:00:00'
            )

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

    cliente = Cliente.objects.get(id_cliente=id_cliente)
    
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

        Trazabilidad.objects.create(
            usuario='Administrador',
            accion='Actualizó un cliente',
            tabla_afectada='clientes',
            fecha_evento='2026-06-21 23:00:00'
        )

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

    cliente = Cliente.objects.get(id_cliente=id_cliente)
    
    if not es_administrador(request.user):
        return HttpResponseForbidden(
            "No tiene permisos para realizar esta acción."
        )

    if request.method == 'POST':

        Trazabilidad.objects.create(
            usuario='Administrador',
            accion='Eliminó un cliente',
            tabla_afectada='clientes',
            fecha_evento='2026-06-21 23:00:00'
        )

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

        cliente = Cliente.objects.get(
            id_cliente=request.POST.get('id_cliente')
        )

        Prestamo.objects.create(
            id_cliente=cliente,
            monto_total=request.POST.get('monto_total'),
            tasa_interes=request.POST.get('tasa_interes'),
            fecha_inicio=request.POST.get('fecha_inicio'),
            fecha_vencimiento=request.POST.get('fecha_vencimiento'),
            estado='activo',
            observaciones=request.POST.get('observaciones')
        )

        Trazabilidad.objects.create(
            usuario='Administrador',
            accion='Creó un préstamo',
            tabla_afectada='prestamos',
            fecha_evento='2026-06-22 00:00:00'
        )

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

        Trazabilidad.objects.create(
            usuario='Administrador',
            accion='Eliminó un préstamo',
            tabla_afectada='prestamos',
            fecha_evento='2026-06-22 00:00:00'
        )

        prestamo.delete()

    return redirect('lista_prestamos')

def login_view(request):

    mensaje = ''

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

            return redirect('/clientes/')

        mensaje = 'Usuario o contraseña incorrectos'

    return render(
        request,
        'login.html',
        {
            'mensaje': mensaje
        }
    )


def logout_view(request):

    logout(request)

    return redirect('/clientes/login/')
