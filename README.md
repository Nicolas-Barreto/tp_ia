# TP_IA - Clasificador de Razas (Oxford Pets)

Proyecto de clasificación de imágenes utilizando el dataset **Oxford-IIIT Pet Dataset**, 
que entrena y compara distintos modelos de redes neuronales para identificar la raza de perros y gatos a partir de una imagen.

## 🔗 Demo en vivo

Probá el clasificador acá: [https://nicob42-clasificador-de-razas.hf.space/](https://nicob42-clasificador-de-razas.hf.space/)

## 📁 Estructura del proyecto

```
tp_ia/
├── ANEXO_TP_IA2026_BARRETO_OXFORD_IIIT_PET.ipynb   # Entrenamiento y comparación de distintos modelos
├── TP_IA2026_BARRETO_OXFORD_IIIT_PET.ipynb         # Guía explicativa: decisiones y los 2 mejores modelos
└── webapp/
    ├── app.py                     # Aplicación web (deploy en Hugging Face Spaces)
    ├── requirements.txt           # Dependencias del proyecto
    └── modelos/                   # Modelos entrenados (.keras) - no incluidos en este repo por tamaño
```

## 🧠 Sobre el proyecto

Se entrenaron y compararon distintos modelos para la tarea de clasificación de razas sobre el dataset Oxford Pets. 
A partir de esos resultados, se seleccionaron los mejores, cuyo análisis y justificación de decisiones están documentados en el segundo notebook.

## 📓 Notebooks

- **ANEXO_TP_IA2026_BARRETO_OXFORD_IIIT_PET.ipynb**: contiene el proceso completo de entrenamiento de los 25 modelos evaluados.
- **TP_IA2026_BARRETO_OXFORD_IIIT_PET.ipynb**: notebook explicativo (con abundante markdown) que documenta las decisiones tomadas durante el proyecto y presenta en detalle los 2 modelos con mejor desempeño.

## ⚙️ Modelos

Los modelos `.keras` no están incluidos en este repositorio por su tamaño. Podés encontrarlos y probarlos 
en vivo en el [Space de Hugging Face](https://nicob42-clasificador-de-razas.hf.space/).

## 🚀 Tecnologías

- Python
- Keras / TensorFlow
- Hugging Face Spaces (deploy)
