# Place your trained model files here

After training in Google Colab:
1. Download your model file (.h5 or .tflite)
2. Place it in this folder
3. Rename to `image_model.h5` or update the path in `app.py`

## Supported formats:
- .h5 (Keras format) - Recommended
- .keras (New Keras 3.0 format)
- .tflite (TensorFlow Lite) - Requires additional code

## Example:
```
models/
├── image_model.h5        # Your image classification model
├── text_model.h5         # Your text classification model (optional)
└── tokenizer.pickle      # For text models (if applicable)
```

**Note**: Model files are ignored by git (.gitignore) to keep repository size small.
