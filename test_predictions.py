from pathlib import Path
import json
import numpy as np
import tensorflow as tf

from src.preprocessing import preprocess_image

model = tf.keras.models.load_model('models/best_model.keras')
classes = json.load(open('data/processed/class_names.json', encoding='utf-8'))
root = Path('data/processed/test')

for class_name in (
    'Pepper__bell___healthy',
    'Pepper__bell___Bacterial_spot',
    'Potato___healthy',
    'Potato___Early_blight',
    'Tomato_healthy',
    'Tomato_Late_blight',
):
    folder = root / class_name
    image_path = next(folder.glob('*'))
    probabilities = model.predict(preprocess_image(image_path, (160, 160)), verbose=0)[0]
    index = int(np.argmax(probabilities))
    print(f'{class_name:55s} -> {classes[index]:55s} {probabilities[index]:.2%}')
