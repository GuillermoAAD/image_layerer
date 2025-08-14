# Image Layerer Script

Este script de Python utiliza la librería Pillow para tomar todas las imágenes de una carpeta de entrada, superponerlas en orden alfabético y guardarlas como una única imagen PNG.

## Requisitos

- Python 3.x

## Instalación y Configuración

1.  **Navega al directorio del proyecto:**
    ```bash
    cd image_layerer
    ```

2.  **Crea y activa un entorno virtual:**
    ```bash
    # Si aún no lo has hecho
    python3 -m venv venv

    # Activa el entorno
    source venv/bin/activate
    ```
    *Nota: En Windows, el comando de activación es `venv\Scripts\activate`.*

3.  **Instala las dependencias necesarias:**
    ```bash
    pip install -r requirements.txt
    ```

## Modo de Uso

1.  **Coloca tus imágenes:**
    Añade todos los archivos de imagen (ej. `.png`, `.jpg`) que deseas combinar en la carpeta `input_images/`. Las imágenes se superpondrán siguiendo el orden alfabético de sus nombres de archivo.

2.  **Ejecuta el script:**
    ```bash
    python merge_images.py
    ```

3.  **Encuentra el resultado:**
    La imagen final se guardará en la carpeta `output/` con el nombre `merged_image.png`.

## Estructura del Proyecto

```
image_layerer/
├── venv/                   # Entorno virtual de Python
├── input_images/           # <-- Coloca tus imágenes de entrada aquí
├── output/                 # <-- La imagen final se guarda aquí
├── merge_images.py         # El script principal
├── requirements.txt        # Lista de dependencias de Python
└── README.md               # Este archivo
```
