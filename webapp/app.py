import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image

# Soporte para HEIC (fotos de iPhone)
try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

# ============================================================
# CARGAR MODELOS
# ============================================================
modelo_cata  = tf.keras.models.load_model("modelo_cata.keras")
modelo_frida = tf.keras.models.load_model("modelo_frida.keras")

# ============================================================
# RAZAS en orden correcto según class_id del list.txt (class_id - 1 = índice)
# ============================================================
razas = [
    "Abyssinian",                # 0
    "american_bulldog",          # 1
    "american_pit_bull_terrier", # 2
    "basset_hound",              # 3
    "beagle",                    # 4
    "Bengal",                    # 5
    "Birman",                    # 6
    "Bombay",                    # 7
    "boxer",                     # 8
    "British_Shorthair",         # 9
    "chihuahua",                 # 10
    "Egyptian_Mau",              # 11
    "english_cocker_spaniel",    # 12
    "english_setter",            # 13
    "german_shorthaired",        # 14
    "great_pyrenees",            # 15
    "havanese",                  # 16
    "japanese_chin",             # 17
    "keeshond",                  # 18
    "leonberger",                # 19
    "Maine_Coon",                # 20
    "miniature_pinscher",        # 21
    "newfoundland",              # 22
    "Persian",                   # 23
    "pomeranian",                # 24
    "pug",                       # 25
    "Ragdoll",                   # 26
    "Russian_Blue",              # 27
    "saint_bernard",             # 28
    "samoyed",                   # 29
    "scottish_terrier",          # 30
    "shiba_inu",                 # 31
    "Siamese",                   # 32
    "Sphynx",                    # 33
    "staffordshire_bull_terrier",# 34
    "wheaten_terrier",           # 35
    "yorkshire_terrier",         # 36
]

# ============================================================
# TRADUCCION
# ============================================================
traduccion_razas = {
    "Abyssinian":                   "Gato Abisinio",
    "Bengal":                       "Gato Bengalí",
    "Birman":                       "Gato Birmano",
    "Bombay":                       "Gato Bombay",
    "British_Shorthair":            "Gato Británico de Pelo Corto",
    "Egyptian_Mau":                 "Gato Mau Egipcio",
    "Maine_Coon":                   "Gato Maine Coon",
    "Persian":                      "Gato Persa",
    "Ragdoll":                      "Gato Ragdoll",
    "Russian_Blue":                 "Gato Azul Ruso",
    "Siamese":                      "Gato Siamés",
    "Sphynx":                       "Gato Sphynx",
    "american_bulldog":             "Perro Bulldog Americano",
    "american_pit_bull_terrier":    "Perro Pit Bull Terrier",
    "basset_hound":                 "Perro Basset Hound",
    "beagle":                       "Perro Beagle",
    "boxer":                        "Perro Bóxer",
    "chihuahua":                    "Perro Chihuahua",
    "english_cocker_spaniel":       "Perro Cocker Spaniel Inglés",
    "english_setter":               "Perro Setter Inglés",
    "german_shorthaired":           "Perro Braco Alemán",
    "great_pyrenees":               "Perro Gran Pirineo",
    "havanese":                     "Perro Habanero",
    "japanese_chin":                "Perro Chin Japonés",
    "keeshond":                     "Perro Keeshond",
    "leonberger":                   "Perro Leonberger",
    "miniature_pinscher":           "Perro Pinscher Miniatura",
    "newfoundland":                 "Perro Terranova",
    "pomeranian":                   "Perro Pomerania",
    "pug":                          "Perro Pug",
    "saint_bernard":                "Perro San Bernardo",
    "samoyed":                      "Perro Samoyedo",
    "scottish_terrier":             "Perro Scottish Terrier",
    "shiba_inu":                    "Perro Shiba Inu",
    "staffordshire_bull_terrier":   "Perro Staffordshire Bull Terrier",
    "wheaten_terrier":              "Perro Wheaten Terrier",
    "yorkshire_terrier":            "Perro Yorkshire Terrier",
}

# Lista legible para mostrar en el accordion
razas_display = """**🐱 Gatos (12 razas)**
Abisinio · Bengalí · Birmano · Bombay · Británico de Pelo Corto · Mau Egipcio · Maine Coon · Persa · Ragdoll · Azul Ruso · Siamés · Sphynx

**🐶 Perros (25 razas)**
Bulldog Americano · Pit Bull Terrier · Basset Hound · Beagle · Bóxer · Chihuahua · Cocker Spaniel Inglés · Setter Inglés · Braco Alemán · Gran Pirineo · Habanero · Chin Japonés · Keeshond · Leonberger · Pinscher Miniatura · Terranova · Pomerania · Pug · San Bernardo · Samoyedo · Scottish Terrier · Shiba Inu · Staffordshire Bull Terrier · Wheaten Terrier · Yorkshire Terrier

⚠️ Si tu mascota no está en esta lista, el resultado puede no ser preciso."""

# ============================================================
# FUNCION DE PREDICCION
# ============================================================
def predecir(imagen, modelo_elegido):
    model = modelo_cata if modelo_elegido == "Modelo Cata" else modelo_frida

    imagen = Image.fromarray(imagen).convert("RGB").resize((224, 224))
    img_array = np.array(imagen) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    predicciones = model.predict(img_array)[0]

    top3_indices = np.argsort(predicciones)[-3:][::-1]
    top3_probs   = predicciones[top3_indices]
    resto        = max(0.0, 1.0 - top3_probs.sum())

    resultado = {}
    for i, idx in enumerate(top3_indices):
        nombre_original  = razas[idx]
        nombre_traducido = traduccion_razas.get(nombre_original, nombre_original)
        resultado[nombre_traducido] = float(top3_probs[i])
    resultado["Otro"] = float(resto)

    return resultado

# ============================================================
# INTERFAZ
# ============================================================
with gr.Blocks(title="¿Qué raza es tu mascota?") as interfaz:
    gr.Markdown("# 🐾 ¿Qué raza es tu mascota?")
    gr.Markdown("Subí una foto de tu perro o gato, elegí el modelo y descubrí su raza.")

    with gr.Accordion("📋 Ver razas soportadas", open=False):
        gr.Markdown(razas_display)

    with gr.Row():
        with gr.Column():
            imagen_input = gr.Image(label="📷 Subí la foto de tu mascota")
            modelo_input = gr.Dropdown(
                choices=["Modelo Cata", "Modelo Frida"],
                label="🤖 Elegir modelo",
                value="Modelo Cata"
            )
            btn = gr.Button("Clasificar", variant="primary")
        with gr.Column():
            output = gr.Label(num_top_classes=4, label="🐾 Razas más probables")

    btn.click(fn=predecir, inputs=[imagen_input, modelo_input], outputs=output)

interfaz.launch()
