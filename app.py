from flask import Flask, render_template, request, jsonify
import os
import numpy as np
from PIL import Image
import tensorflow as tf
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create necessary folders
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs('models', exist_ok=True)

# Model Configuration - CUSTOMIZE THESE FOR YOUR PROJECT
IMG_SIZE = (224, 224)  # Change to match your model's input size
IMAGE_CLASSES = ['Class_0', 'Class_1', 'Class_2']  # Replace with your actual class names

# Global variables for models
image_model = None
text_model = None

# Load Models
def load_image_model():
    """Load the trained image classification model"""
    global image_model
    model_path = 'models/image_model.h5'  # or .keras or .tflite
    
    if os.path.exists(model_path):
        try:
            image_model = tf.keras.models.load_model(model_path)
            print(f"✓ Image model loaded successfully from {model_path}")
            return True
        except Exception as e:
            print(f"✗ Error loading image model: {e}")
            return False
    else:
        print(f"⚠ Model file not found at {model_path}")
        print(f"  Please place your trained model in the 'models' folder")
        return False

def load_text_model():
    """Load the trained text classification model (optional)"""
    global text_model
    model_path = 'models/text_model.h5'
    
    if os.path.exists(model_path):
        try:
            text_model = tf.keras.models.load_model(model_path)
            print(f"✓ Text model loaded successfully from {model_path}")
            return True
        except Exception as e:
            print(f"✗ Error loading text model: {e}")
            return False
    return False

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_image(image_path):
    """Preprocess image for model prediction"""
    try:
        # Load image
        img = Image.open(image_path)
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Resize to model input size
        img = img.resize(IMG_SIZE)
        
        # Convert to numpy array
        img_array = np.array(img)
        
        # Normalize pixel values (0-255 to 0-1)
        img_array = img_array.astype('float32') / 255.0
        
        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)
        
        return img_array
    except Exception as e:
        print(f"Error preprocessing image: {e}")
        return None

@app.route('/')
def index():
    """Main page - Image Classification"""
    model_loaded = image_model is not None
    return render_template('index.html', model_loaded=model_loaded, classes=IMAGE_CLASSES)

@app.route('/text-classifier')
def text_classifier():
    """Text Classification page"""
    model_loaded = text_model is not None
    return render_template('text_classifier.html', model_loaded=model_loaded)

@app.route('/predict-image', methods=['POST'])
def predict_image():
    """Handle image prediction requests"""
    if image_model is None:
        return jsonify({
            'success': False,
            'error': 'Model not loaded. Please place your trained model in the models folder.'
        }), 500
    
    # Check if file is in request
    if 'file' not in request.files:
        return jsonify({'success': False, 'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    # Check if file is selected
    if file.filename == '':
        return jsonify({'success': False, 'error': 'No file selected'}), 400
    
    # Check if file type is allowed
    if not allowed_file(file.filename):
        return jsonify({'success': False, 'error': 'File type not allowed'}), 400
    
    try:
        # Save file temporarily
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Preprocess image
        processed_image = preprocess_image(filepath)
        
        if processed_image is None:
            return jsonify({'success': False, 'error': 'Error processing image'}), 500
        
        # Make prediction
        predictions = image_model.predict(processed_image, verbose=0)
        predicted_class_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class_idx])
        
        # Get all class probabilities
        class_probabilities = {}
        for idx, class_name in enumerate(IMAGE_CLASSES):
            class_probabilities[class_name] = float(predictions[0][idx])
        
        # Clean up - delete uploaded file
        os.remove(filepath)
        
        return jsonify({
            'success': True,
            'predicted_class': IMAGE_CLASSES[predicted_class_idx],
            'confidence': confidence,
            'all_predictions': class_probabilities
        })
        
    except Exception as e:
        # Clean up on error
        if os.path.exists(filepath):
            os.remove(filepath)
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/predict-text', methods=['POST'])
def predict_text():
    """Handle text prediction requests"""
    if text_model is None:
        return jsonify({
            'success': False,
            'error': 'Text model not loaded. Please place your trained text model in the models folder.'
        }), 500
    
    data = request.get_json()
    text = data.get('text', '')
    
    if not text:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    
    try:
        # TODO: Implement text preprocessing based on your model
        # This is a placeholder - customize for your text model
        # processed_text = preprocess_text(text)
        # predictions = text_model.predict(processed_text)
        
        return jsonify({
            'success': False,
            'error': 'Text classification not implemented yet. Customize this endpoint for your text model.'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'image_model_loaded': image_model is not None,
        'text_model_loaded': text_model is not None
    })

if __name__ == '__main__':
    print("=" * 60)
    print("ML Web Deployment Server")
    print("=" * 60)
    
    # Try to load models
    print("\nLoading models...")
    load_image_model()
    load_text_model()
    
    print("\n" + "=" * 60)
    print("Server starting...")
    print("Open your browser and go to: http://localhost:5000")
    print("=" * 60 + "\n")
    
    # Start Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
