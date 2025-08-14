import os
from PIL import Image

# --- Configuración ---
INPUT_DIR = "input_images"
OUTPUT_DIR = "output"
OUTPUT_FILENAME = "merged_image.png"
# -------------------

# Asegurarse de que el directorio de salida exista
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# Obtener la lista de imágenes y ordenarlas alfabéticamente
image_files = sorted([
    f for f in os.listdir(INPUT_DIR) 
    if f.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif"))
])

if not image_files:
    print(f"No se encontraron imágenes en la carpeta '{INPUT_DIR}'")
    exit()

print(f"Se encontraron {len(image_files)} imágenes. Procesando...")

# Cargar la primera imagen como base
base_image_path = os.path.join(INPUT_DIR, image_files[0])
base_image = Image.open(base_image_path).convert("RGBA")

# Superponer las imágenes restantes
for filename in image_files[1:]:
    print(f" - Superponiendo {filename}")
    image_path = os.path.join(INPUT_DIR, filename)
    
    # Abrir la imagen a superponer
    overlay_image = Image.open(image_path).convert("RGBA")
    
    # Asegurarse de que la imagen a superponer tenga el mismo tamaño que la base
    if overlay_image.size != base_image.size:
        print(f"   - Redimensionando {filename} de {overlay_image.size} a {base_image.size}")
        overlay_image = overlay_image.resize(base_image.size)

    # Pegar la imagen usando su propio canal alfa como máscara para transparencias
    base_image.paste(overlay_image, (0, 0), overlay_image)

# Guardar la imagen final
output_path = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)
base_image.save(output_path, "PNG")

print(f"\n¡Éxito! La imagen combinada se ha guardado en: {output_path}")
