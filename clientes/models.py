from django.db import models


class Cliente(models.Model):
    id_cliente = models.BigAutoField(primary_key=True)
    cedula = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(max_length=100, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    estado = models.CharField(max_length=10, default='activo')
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = 'clientes'

    def __str__(self):
        return self.nombre


class Prestamo(models.Model):
    id_prestamo = models.BigAutoField(primary_key=True)

    id_cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        db_column='id_cliente'
    )

    monto_total = models.DecimalField(max_digits=12, decimal_places=2)
    tasa_interes = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    fecha_inicio = models.DateField()
    fecha_vencimiento = models.DateField()
    estado = models.CharField(max_length=20, default='activo')
    observaciones = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = 'prestamos'

    def __str__(self):
        return f"Prestamo #{self.id_prestamo}"


class Trazabilidad(models.Model):
    id = models.BigAutoField(primary_key=True)
    usuario = models.CharField(max_length=100)
    accion = models.CharField(max_length=255)
    tabla_afectada = models.CharField(max_length=50)
    fecha_evento = models.DateTimeField()

    class Meta:
        db_table = 'trazabilidad'

    def __str__(self):
        return self.accion