# ojetivo General
Crear una aplicación de consola en Python que permita:

- Iniciar sesión usando datos almacenados en un archivo CSV.
- Acceder a un menú protegido donde se realice un CRUD completo sobre usuarios.
- Almacenar toda la información de manera persistente en archivos CSV.
---

## Planteamiento del Problema
Una empresa necesita un sistema local para administrar su lista de usuarios.
Para garantizar seguridad básica, todos los empleados deben iniciar sesión antes de acceder al sistema.

Después del inicio de sesión, el usuario tendrá acceso a un CRUD para gestionar información como:

- Nombres
- Apellidos
- Correos
Toda la información debe almacenarse y actualizarse usando **archivos CSV**.

## Justificación
Esta actividad permite practicar:

- Lectura y escritura de archivos CSV
- Validación de credenciales para inicio de sesión
- Construcción de menús interactivos
- Implementación de CRUD
- Buenas prácticas de modularización con funciones
Es un ejercicio ideal para introducir persistencia de datos en aplicaciones reales.

## Requerimientos
1. Mostrar un "formulario" de inicio de sesión al iniciar el programa.
2. Validar usuario y contraseña leyendo **login.csv**.
3. Permitir el acceso solo si las credenciales son correctas.
4. Después del login, mostrar un menú CRUD.
5. CRUD de usuarios almacenado en usuarios.csv:
    - Crear usuario
    - Listar usuarios
    - Actualizar usuario por correo
    - Eliminar usuario
    - Buscar usuario por correo

6. Crear automáticamente los archivos CSV si no existen.
7. El programa debe manejar errores y evitar fallos.