# Quick Start Guide

## For Students: Simple 5-Step Process

### Step 1: Train Your Model in Google Colab
1. Open Google Colab: https://colab.research.google.com
2. Upload the training notebook:
   - For images: `training_examples/train_image_model.ipynb`
   - For text: `training_examples/train_text_model.ipynb`
3. Follow the notebook instructions
4. Download the trained model file (`.h5` file)

### Step 2: Setup Your Local Environment
```powershell
# Install Python (if not already installed)
# Download from: https://www.python.org/downloads/

# Open PowerShell/Terminal in this folder
# Install required packages
pip install -r requirements.txt
```

### Step 3: Add Your Model
1. Put your downloaded model file in the `models/` folder
2. Rename it to `image_model.h5` (or update path in `app.py`)

### Step 4: Configure Your Classes
Open `app.py` and update line 25:
```python
IMAGE_CLASSES = ['Cat', 'Dog', 'Bird']  # Replace with YOUR class names
```

### Step 5: Run the Application
```powershell
python app.py
```

Then open: http://localhost:5000

---

## Common Issues & Solutions

### Issue: "Model file not found"
**Solution**: Make sure your model file is named `image_model.h5` and placed in the `models/` folder

### Issue: "Wrong predictions"
**Solution**: 
- Check that IMAGE_CLASSES matches your training labels EXACTLY
- Check that IMG_SIZE matches your training image size
- Verify the order of classes matches your training

### Issue: "Module not found"
**Solution**: 
```powershell
pip install -r requirements.txt
```

### Issue: "Port already in use"
**Solution**: Change the port in `app.py` (last line):
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed from 5000
```

---

## Workflow Diagram

```
┌─────────────────┐
│  Google Colab   │
│  Train Model    │
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│ Download .h5    │
│    file         │
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│ Place in        │
│ models/ folder  │
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│ Update classes  │
│ in app.py       │
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│  Run: python    │
│    app.py       │
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│  Open browser   │
│  localhost:5000 │
└─────────────────┘
```

---

## File Structure

```
your-project/
│
├── app.py                          # Main Flask server
├── requirements.txt                # Python dependencies
├── README.md                       # Full documentation
├── QUICK_START.md                 # This file
│
├── models/                         # Put your trained models here
│   └── image_model.h5             # Your trained model
│
├── static/
│   ├── css/
│   │   └── style.css              # Website styling
│   └── js/
│       └── script.js              # Frontend logic
│
├── templates/
│   ├── index.html                 # Image classifier page
│   └── text_classifier.html      # Text classifier page
│
└── training_examples/
    ├── train_image_model.ipynb    # Colab notebook for images
    └── train_text_model.ipynb     # Colab notebook for text
```

---

## Comparison with Android Studio Approach

| Step | Android Studio | This Web Template |
|------|----------------|-------------------|
| **1. Train** | Colab → .tflite | Colab → .h5 |
| **2. Transfer** | Copy to android/assets | Copy to models/ |
| **3. Frontend** | Java/Kotlin | HTML/JS |
| **4. Backend** | TFLite Interpreter | Flask + TensorFlow |
| **5. UI** | XML layouts | HTML/CSS |
| **6. Deploy** | APK file | Web server |

**Advantages of Web:**
- ✅ Works on ANY device (phone, tablet, laptop)
- ✅ No installation needed
- ✅ Easy to update (just replace model file)
- ✅ Simpler code (no Java/Kotlin)
- ✅ Can deploy online easily

---

## Next Steps After Basic Setup

1. **Customize the look**: Edit `static/css/style.css`
2. **Add features**: Modify `app.py` and `static/js/script.js`
3. **Deploy online**: Use Heroku, PythonAnywhere, or AWS
4. **Add authentication**: Implement user login
5. **Add history**: Save predictions to database

---

## Need Help?

1. Check the main README.md for detailed documentation
2. Review the training notebooks for examples
3. Make sure all files are in the correct folders
4. Verify your Python version is 3.8 or higher

## Tips
- Start with a small model (< 100MB) for testing
- Use .h5 format (easiest to work with)
- Test locally before deploying online
- Keep a copy of your training notebook
