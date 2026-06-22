# MiniSoloDeudasDjango

## Descripción

MiniSoloDeudasDjango es una aplicación web desarrollada en Django para la gestión de clientes y préstamos.

El sistema permite administrar clientes, registrar préstamos, controlar accesos mediante autenticación y roles, aplicar validaciones mediante expresiones regulares y mantener medidas básicas de seguridad.

---

## Tecnologías Utilizadas

* Python 3.13
* Django 4.2
* MariaDB
* Bootstrap 5
* HTML5
* CSS3
* JavaScript
* Git y GitHub

---

## Funcionalidades

### Gestión de Clientes

* Registrar clientes
* Editar clientes
* Eliminar clientes
* Consultar clientes

### Gestión de Préstamos

* Registrar préstamos
* Consultar préstamos

### Seguridad

* Inicio de sesión
* Control de acceso mediante roles
* Protección CSRF
* Cookies seguras
* Protección contra Clickjacking
* Protección XSS básica

### Validaciones

* Validación de cédula mediante expresiones regulares
* Validación de nombres
* Validación de teléfonos

### Alertas

* Confirmación antes de eliminar registros

---

## Roles del Sistema

### Administrador

* Crear clientes
* Editar clientes
* Eliminar clientes
* Crear préstamos
* Acceso total al sistema

### Operador

* Consultar clientes
* Consultar préstamos

---

## Base de Datos

Base de datos utilizada:

```sql
minisolodeudas
```

Tablas principales:

* clientes
* prestamos
* trazabilidad

---

## Instalación

1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
```

2. Entrar al proyecto

```bash
cd MiniSoloDeudasDjango
```

3. Instalar dependencias

```bash
pip install django==4.2.23
pip install mysqlclient
```

4. Configurar la base de datos en `settings.py`

5. Ejecutar el servidor

```bash
python manage.py runserver
```

---

## Patrones de Diseño Utilizados

### MVT (Model View Template)

Patrón principal utilizado por Django.

* Models → models.py
* Views → views.py
* Templates → HTML

### ORM

Utilizado para interactuar con la base de datos sin escribir SQL manualmente.

Ejemplo:

```python
Cliente.objects.all()
Prestamo.objects.create()
```

### Facade

El ORM de Django simplifica operaciones complejas de base de datos mediante una interfaz sencilla.

### Singleton

Django administra de forma centralizada configuraciones y conexiones compartidas.

---

## Autor

Mateo piedrahita

Proyecto académico desarrollado para la asignatura de Desarrollo Web Seguro.
