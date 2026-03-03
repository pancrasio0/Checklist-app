# Guía de Uso

Esta es una aplicación simple de escritorio para gestionar tu inventario o lista de objetos.

## Requisitos
- Tener instalado **Python**. (Si no lo tienes, descárgalo en [python.org](https://www.python.org/downloads/)).
- No se requiere ninguna librería externa adicional, usa las que vienen por defecto con Python (`tkinter`, `json`).

## Cómo Ejecutar
1. Abre esta carpeta.
2. Haz doble clic en el archivo `ejecutar_checklist.bat` (si lo creé) o abre una terminal y escribe:
   ```bash
   python checklist.py
   ```

## Funcionalidades
- **Agregar**: Presiona el botón azul "+ Agregar Objeto" abajo.
- **Editar**: Escribe directamente en las casillas.
- **Colores**:
    - **Verde**: Tienes la cantidad suficiente o más (Actual >= Esperado).
    - **Rojo**: Te falta cantidad (Actual < Esperado).
- **Guardado**: Todo se guarda automáticamente en `checklist_data.json` cada vez que escribes.
- **Borrar**: Usa el botón rojo 'x' al lado de cada fila.

