import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import cifar10
from tensorflow.keras.utils import to_categorical
import matplotlib.pyplot as plt
import numpy as np

print("Cargando dataset CIFAR-10...")
(x_train, y_train), (x_test, y_test) = cifar10.load_data()

print(f"Datos de entrenamiento: {x_train.shape}")
print(f"Datos de prueba: {x_test.shape}")
x_train = x_train.astype("float32") / 255.0
x_test = x_test.astype("float32") / 255.0
y_train = to_categorical(y_train, 10)
y_test = to_categorical(y_test, 10)

print("\nCreando modelo CNN...")
modelo = models.Sequential()

from tensorflow.keras import layers, models
modelo = models.Sequential()
modelo.add(layers.Conv2D(32, (3, 3), activation="relu", input_shape=(32, 32, 3)))
modelo.add(layers.MaxPooling2D((2, 2)))
modelo.add(layers.Conv2D(64, (3, 3), activation="relu"))
modelo.add(layers.MaxPooling2D((2, 2)))
modelo.add(layers.Conv2D(128, (3, 3), activation="relu"))
modelo.add(layers.Flatten())
modelo.add(layers.Dense(128, activation="relu"))
modelo.add(layers.Dense(10, activation="softmax"))

modelo.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

print("\nEntrenando modelo...")
historia = modelo.fit(
    x_train, y_train,
    epochs=10,
    batch_size=64,
    validation_split=0.1,
    verbose=1
)

print("\nEvaluando modelo...")
test_loss, test_acc = modelo.evaluate(x_test, y_test, verbose=0)
print(f"\nPrecisión en test: {test_acc*100:.2f}%")
print(f"Pérdida en test: {test_loss:.4f}")

plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.plot(historia.history['accuracy'], label='Entrenamiento')
plt.plot(historia.history['val_accuracy'], label='Validación')
plt.title('Precisión del Modelo')
plt.xlabel('Época')
plt.ylabel('Precisión')
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(historia.history['loss'], label='Entrenamiento')
plt.plot(historia.history['val_loss'], label='Validación')
plt.title('Pérdida del Modelo')
plt.xlabel('Época')
plt.ylabel('Pérdida')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

clases = ['avión', 'auto', 'ave', 'gato', 'ci',
          'perro', 'rana', 'caballo', 'barco', 'camión']

print("\nMostrando predicciones aleatorias...")
plt.figure(figsize=(15, 6))
for i in range(6):
    idx = np.random.randint(0, len(x_test))
    img = x_test[idx]
    label_real = np.argmax(y_test[idx])

import matplotlib.pyplot as plt
import numpy as np
from tensorflow.keras.datasets import cifar10
from tensorflow.keras.models import load_model

(x_train, y_train), (x_test, y_test) = cifar10.load_data()
x_test = x_test.astype("float32") / 255.0
clases = ["avión", "auto", "pájaro", "gato", "ciervo",
          "perro", "rana", "caballo", "barco", "camión"]

plt.figure(figsize=(10, 6))
for i in range(6):
    img = x_test[i]
    label_real = int(y_test[i])
    label_pred = predicciones[i]

    plt.subplot(2, 3, i + 1)
    plt.imshow(img)



