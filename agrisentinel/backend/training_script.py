"""
Script d'entraînement - Modèle de Détection des Maladies des Cultures
========================================================================

AgriSentinel Africa - Pilier 1 (Intelligence Artificielle Visuelle)

Ce script décrit le pipeline d'entraînement du modèle de production
qui remplacera le moteur de règles du prototype (vision_model.py).

Il N'EST PAS EXÉCUTÉ dans l'environnement de prototypage (absence de
GPU et de dataset volumineux), mais documente la méthodologie complète
retenue, conformément au critère "Faisabilité technique" du STIC'26.

Prérequis (environnement de production / cloud GPU) :
    pip install tensorflow keras-tuner

Dataset cible :
    - Base PlantVillage (≈ 54 000 images, 38 classes : maladies de
      tomate, pomme de terre, maïs, etc.)
    - Étendue avec un corpus d'images locales collectées via
      l'application mobile (cacao, manioc, igname, riz - cultures
      ouest-africaines), annotées avec l'aide d'agronomes partenaires.

Stratégie : Transfer Learning
    On part d'un modèle pré-entraîné sur ImageNet (EfficientNet-B0,
    ~5.3M paramètres - choisi pour son bon ratio précision/poids,
    important pour un déploiement mobile/edge en zone rurale à
    connectivité limitée), on gèle les couches convolutionnelles de
    base et on entraîne uniquement la tête de classification, puis on
    affine (fine-tuning) les dernières couches sur le dataset cible.
"""

# --- Le code ci-dessous est fourni à titre de spécification technique ---
# --- Il nécessite TensorFlow et n'est pas exécuté dans le prototype  ---

TRAINING_CONFIG = {
    "base_model": "EfficientNetB0",
    "weights": "imagenet",
    "input_shape": (224, 224, 3),
    "num_classes": 38,          # classes PlantVillage + classes locales ajoutées
    "batch_size": 32,
    "epochs_frozen": 10,        # entraînement de la tête uniquement
    "epochs_finetune": 15,      # fine-tuning des dernières couches
    "learning_rate_frozen": 1e-3,
    "learning_rate_finetune": 1e-5,
    "data_augmentation": [
        "rotation (+-25°)",
        "zoom (+-15%)",
        "flip horizontal",
        "variation de luminosité (+-20%) - simule conditions terrain",
    ],
    "validation_split": 0.2,
    "target_metrics": {
        "accuracy_minimum": 0.90,
        "f1_score_minimum": 0.85,
    },
}


def build_model():
    """
    Construit le modèle par transfer learning.

    Exemple d'implémentation (TensorFlow/Keras) :

        import tensorflow as tf
        from tensorflow.keras import layers, models

        base = tf.keras.applications.EfficientNetB0(
            include_top=False,
            weights="imagenet",
            input_shape=TRAINING_CONFIG["input_shape"],
        )
        base.trainable = False  # phase 1 : couches gelées

        model = models.Sequential([
            base,
            layers.GlobalAveragePooling2D(),
            layers.Dropout(0.3),
            layers.Dense(128, activation="relu"),
            layers.Dense(TRAINING_CONFIG["num_classes"], activation="softmax"),
        ])

        model.compile(
            optimizer=tf.keras.optimizers.Adam(
                TRAINING_CONFIG["learning_rate_frozen"]
            ),
            loss="categorical_crossentropy",
            metrics=["accuracy"],
        )
        return model
    """
    raise NotImplementedError(
        "Spécification fournie pour le dossier technique. "
        "Implémentation à exécuter en environnement GPU (Google Colab, "
        "Kaggle Notebooks, ou cloud GPU partenaire)."
    )


def export_for_deployment(model):
    """
    Export du modèle pour déploiement edge / mobile.

    En production, le modèle serait converti au format TensorFlow
    Lite (quantization int8) pour permettre :
      - une inférence directement sur le smartphone de l'agriculteur,
        utilisable même en zone à faible connectivité,
      - un fallback serveur pour les analyses drone (volumes plus
        importants, images haute résolution).

    Exemple :
        converter = tf.lite.TFLiteConverter.from_keras_model(model)
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        tflite_model = converter.convert()
        with open("agrisentinel_vision_v1.tflite", "wb") as f:
            f.write(tflite_model)
    """
    raise NotImplementedError("Spécification fournie pour le dossier technique.")


if __name__ == "__main__":
    print(
        "Ce script documente la méthodologie d'entraînement du modèle de "
        "production. Il nécessite TensorFlow et un environnement GPU. "
        "Le prototype fonctionnel utilise vision_model.py (moteur de "
        "règles agronomiques) en attendant l'entraînement du modèle final."
    )
