# Patrones de Diseño Utilizados en MiniSoloDeudasDjango

## Introducción

El proyecto MiniSoloDeudasDjango fue desarrollado utilizando Django, framework que implementa varios patrones de diseño de software para facilitar el desarrollo, mantenimiento y escalabilidad de aplicaciones web.

---

# 1. Patrón MVT (Model - View - Template)

Django utiliza el patrón MVT, una variante del patrón MVC.

## Model

Representa los datos y la lógica de acceso a la base de datos.

Ejemplos:

```python
class Cliente(models.Model):
    cedula = models.CharField(max_length=20)
```

```python
class Prestamo(models.Model):
    monto_total = models.DecimalField(max_digits=12, decimal_places=2)
```

## View

Contiene la lógica del sistema y responde a las solicitudes del usuario.

Ejemplo:

```python
def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'clientes/index.html')
```

## Template

Define la interfaz gráfica presentada al usuario.

Ejemplo:

```html
clientes/index.html
prestamos/index.html
base.html
```

---

# 2. Patrón ORM (Object Relational Mapping)

El ORM de Django permite trabajar con objetos Python en lugar de escribir consultas SQL manualmente.

Ejemplos:

```python
Cliente.objects.all()
```

```python
Cliente.objects.create(
    nombre='Juan'
)
```

```python
Prestamo.objects.filter(
    estado='activo'
)
```

Beneficios:

- Menor cantidad de código SQL.
- Mayor seguridad.
- Mejor mantenimiento.

---

# 3. Patrón Facade

El ORM de Django funciona como una fachada (Facade).

Oculta la complejidad de las consultas SQL y proporciona métodos simples para interactuar con la base de datos.

Ejemplo:

```python
Cliente.objects.get(id_cliente=1)
```

Internamente Django genera automáticamente la consulta SQL correspondiente.

Beneficios:

- Simplifica el acceso a datos.
- Reduce errores.
- Mejora la legibilidad del código.

---

# 4. Patrón Singleton

Django utiliza configuraciones centralizadas que funcionan bajo el concepto de Singleton.

Ejemplo:

```python
settings.py
```

Toda la aplicación utiliza una única configuración compartida.

Beneficios:

- Configuración centralizada.
- Evita duplicación de recursos.
- Facilita mantenimiento.

---

# 5. Patrón Template

Django utiliza el motor de plantillas para reutilizar estructuras HTML.

Ejemplo:

```html
{% extends 'base.html' %}
```

Permite heredar:

- Menús
- Encabezados
- Estilos
- Estructuras comunes

Beneficios:

- Reutilización de código.
- Menor duplicación.
- Mantenimiento más sencillo.

---

# Conclusión

El proyecto MiniSoloDeudasDjango implementa varios patrones de diseño proporcionados por Django:

- MVT (Model View Template)
- ORM (Object Relational Mapping)
- Facade
- Singleton
- Template

Estos patrones permiten construir una aplicación organizada, segura, mantenible y escalable.