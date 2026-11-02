# Checklist

Aplicación de escritorio en Python para organizar listas por categorías. Cada categoría contiene elementos con un valor actual y uno esperado; la interfaz indica visualmente cuándo se alcanza el objetivo.

## Requisitos

- Python 3
- Tkinter, incluido habitualmente con Python

No requiere paquetes externos.

## Ejecutar

En Windows, abre `ejecutar_checklist.bat`. También puedes iniciarla desde una terminal:

```bash
python checklist.py
```

## Funciones

- Crear y eliminar categorías.
- Añadir, editar y eliminar elementos.
- Registrar el valor actual y el valor esperado de cada elemento.
- Guardar los datos automáticamente en `checklist_data.json`, en la carpeta desde la que se ejecuta la aplicación.
- Ver el progreso de cada categoría mediante colores.

Los datos se guardan localmente en el equipo.
