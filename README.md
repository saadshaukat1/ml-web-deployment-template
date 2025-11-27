# ML Web Deployment Template

Easy web-based deployment for your Deep Learning models (Image Classification & Text Classification)

## Overview

This template allows students to:
1. Train models in Google Colab (CNN for images, RNN/LSTM for text)
2. Save trained models (.h5, .keras, or .tflite format)
3. Deploy on a web interface where users can:
   - Upload images for classification
   - Enter text for classification
   - See real-time predictions

## Project Structure

```
ml-web-deployment-template/
├── app.py                  # Flask backend server
├── models/                 # Place your trained models here
│   ├── image_model.h5     # Your trained image model
│   └── text_model.h5      # Your trained text model (optional)
├── static/
│   ├── css/
│   │   └── style.css      # Styling
│   └── js/
│       └── script.js      # Frontend logic
├── templates/
│   ├── index.html         # Main page
│   └── text_classifier.html  # Text classification page
├── uploads/               # Temporary image storage
├── training_examples/     # Example Colab notebooks
│   ├── train_image_model.ipynb
│   └── train_text_model.ipynb
└── requirements.txt       # Python dependencies
```

## Quick Start Guide

### Step 1: Train Your Model in Google Colab

**For Image Classification:**
```python
# Train your CNN model in Colab
model = Sequential([...])
model.compile(...)
model.fit(...)

# Save the model
model.save('my_image_model.h5')

# Or save as TFLite (for smaller size)
converter = tf.lite.TFLiteConverter.from_keras_model(model)
tflite_model = converter.convert()
with open('my_image_model.tflite', 'wb') as f:
    f.write(tflite_model)
```

**For Text Classification:**
```python
# Train your model
model = Sequential([...])
model.compile(...)
model.fit(...)

# Save the model
model.save('my_text_model.h5')
```

### Step 2: Setup Local Environment

1. Install Python 3.8 or higher
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Step 3: Add Your Trained Model

1. Download your trained model from Colab (.h5, .keras, or .tflite file)
2. Place it in the `models/` folder
3. Rename it to `image_model.h5` or update the model path in `app.py`

### Step 4: Configure Classes

Edit `app.py` and update your class names:

```python
# For image classification
IMAGE_CLASSES = ['Cat', 'Dog', 'Bird']  # Your classes

# For text classification (if using)
TEXT_CLASSES = ['Positive', 'Negative', 'Neutral']  # Your classes
```

### Step 5: Run the Application

```bash
python app.py
```

Open your browser and go to: `http://localhost:5000`

## How It Works

### Image Classification Flow:
1. User opens web page
2. User clicks "Browse" button to select an image
3. Image preview shows on the page
4. User clicks "Predict" button
5. Image is sent to Flask backend
6. Model processes the image and returns prediction
7. Result is displayed with confidence scores

### Text Classification Flow:
1. User navigates to text classifier page
2. User types or pastes text
3. User clicks "Classify" button
4. Text is sent to Flask backend
5. Model processes text and returns prediction
6. Result is displayed with confidence scores

## Model Format Support

- **H5 Format** (.h5): Standard Keras format - Easiest to use
- **Keras Format** (.keras): New Keras 3.0 format
- **TFLite Format** (.tflite): Smaller size, needs conversion code

## Customization

### Changing Image Size
Edit `app.py`:
```python
IMG_SIZE = (224, 224)  # Change to your model's input size
```

### Adding More Features
- Add image capture from webcam
- Add batch prediction
- Add model comparison
- Save prediction history

## Troubleshooting

**Model not loading:**
- Check model path in `app.py`
- Ensure model file is in `models/` folder
- Try using .h5 format instead of .tflite

**Prediction errors:**
- Verify image size matches training size
- Check class names array matches training labels
- Ensure image preprocessing matches training

**Port already in use:**
```bash
python app.py --port 5001
```

## Tips for Students

1. **Keep models small**: Use model compression or quantization
2. **Document your classes**: Note exact class names and order
3. **Save preprocessing**: Save the same preprocessing used in training
4. **Test locally first**: Before deploying to cloud
5. **Use version control**: Keep track of different model versions

## Next Steps

- Deploy to cloud (Heroku, PythonAnywhere, AWS)
- Add user authentication
- Create mobile-responsive design
- Add model performance metrics
- Implement A/B testing for models

## License

MIT License - Feel free to use for your projects!
