import os
from PIL import Image

# Ruta de la carpeta donde están las imágenes JPG
carpeta_entrada = "botas"
carpeta_salida = "imagenes_webp"

# Crear carpeta de salida si no existe
os.makedirs(carpeta_salida, exist_ok=True)

# Recorrer todos los archivos en la carpeta de entrada
for archivo in os.listdir(carpeta_entrada):
    if archivo.lower().endswith(".jpg") or archivo.lower().endswith(".jpeg"):
        ruta_entrada = os.path.join(carpeta_entrada, archivo)
        nombre_sin_ext = os.path.splitext(archivo)[0]
        ruta_salida = os.path.join(carpeta_salida, f"{nombre_sin_ext}.webp")

        # Abrir y convertir la imagen
        try:
            imagen = Image.open(ruta_entrada).convert("RGB")
            imagen.save(ruta_salida, "webp", quality=80)  # quality=80 es buena calidad y menor peso
            print(f"✅ Convertido: {archivo} → {nombre_sin_ext}.webp")
        except Exception as e:
            print(f"❌ Error con {archivo}: {e}")

print("🎯 Conversión completa.")
