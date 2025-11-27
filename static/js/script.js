// Image upload and prediction handling

// DOM Elements
const uploadBox = document.getElementById('uploadBox');
const imageInput = document.getElementById('imageInput');
const uploadPlaceholder = document.getElementById('uploadPlaceholder');
const imagePreview = document.getElementById('imagePreview');
const previewImg = document.getElementById('previewImg');
const removeBtn = document.getElementById('removeBtn');
const predictBtn = document.getElementById('predictBtn');
const resultsSection = document.getElementById('resultsSection');
const errorMessage = document.getElementById('errorMessage');
const spinner = document.getElementById('spinner');
const btnText = document.getElementById('btnText');

let selectedFile = null;

// Event Listeners
uploadBox.addEventListener('click', () => imageInput.click());
imageInput.addEventListener('change', handleFileSelect);
removeBtn.addEventListener('click', handleRemoveImage);
predictBtn.addEventListener('click', handlePredict);

// Drag and Drop
uploadBox.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadBox.classList.add('drag-over');
});

uploadBox.addEventListener('dragleave', () => {
    uploadBox.classList.remove('drag-over');
});

uploadBox.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadBox.classList.remove('drag-over');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFile(files[0]);
    }
});

// File handling
function handleFileSelect(e) {
    const file = e.target.files[0];
    if (file) {
        handleFile(file);
    }
}

function handleFile(file) {
    // Validate file type
    const allowedTypes = ['image/png', 'image/jpeg', 'image/jpg', 'image/gif', 'image/bmp'];
    if (!allowedTypes.includes(file.type)) {
        showError('Invalid file type. Please upload a PNG, JPG, JPEG, GIF, or BMP image.');
        return;
    }

    // Validate file size (16MB max)
    const maxSize = 16 * 1024 * 1024;
    if (file.size > maxSize) {
        showError('File too large. Maximum size is 16MB.');
        return;
    }

    selectedFile = file;
    displayImagePreview(file);
    hideError();
}

function displayImagePreview(file) {
    const reader = new FileReader();
    
    reader.onload = (e) => {
        previewImg.src = e.target.result;
        uploadPlaceholder.style.display = 'none';
        imagePreview.style.display = 'block';
        predictBtn.disabled = false;
    };
    
    reader.readAsDataURL(file);
}

function handleRemoveImage(e) {
    e.stopPropagation();
    selectedFile = null;
    imageInput.value = '';
    uploadPlaceholder.style.display = 'flex';
    imagePreview.style.display = 'none';
    predictBtn.disabled = true;
    resultsSection.style.display = 'none';
    hideError();
}

async function handlePredict() {
    if (!selectedFile) {
        showError('Please select an image first');
        return;
    }

    // Show loading state
    predictBtn.disabled = true;
    spinner.style.display = 'inline-block';
    btnText.textContent = 'Predicting...';
    hideError();
    resultsSection.style.display = 'none';

    // Prepare form data
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
        const response = await fetch('/predict-image', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            displayResults(data);
        } else {
            showError(data.error || 'Prediction failed');
        }
    } catch (error) {
        showError('Error: ' + error.message);
    } finally {
        // Reset button state
        predictBtn.disabled = false;
        spinner.style.display = 'none';
        btnText.textContent = 'Predict';
    }
}

function displayResults(data) {
    // Display main prediction
    document.getElementById('predictedClass').textContent = data.predicted_class;
    document.getElementById('confidenceValue').textContent = 
        (data.confidence * 100).toFixed(2) + '%';
    
    // Update confidence bar
    const confidenceBar = document.getElementById('confidenceBar');
    confidenceBar.style.width = (data.confidence * 100) + '%';
    
    // Color code based on confidence
    if (data.confidence > 0.8) {
        confidenceBar.style.backgroundColor = '#10b981';
    } else if (data.confidence > 0.5) {
        confidenceBar.style.backgroundColor = '#f59e0b';
    } else {
        confidenceBar.style.backgroundColor = '#ef4444';
    }

    // Display all predictions
    const allPredictionsDiv = document.getElementById('allPredictions');
    allPredictionsDiv.innerHTML = '';

    // Sort predictions by probability
    const sortedPredictions = Object.entries(data.all_predictions)
        .sort((a, b) => b[1] - a[1]);

    sortedPredictions.forEach(([className, probability]) => {
        const predItem = document.createElement('div');
        predItem.className = 'prediction-item';
        
        predItem.innerHTML = `
            <div class="pred-label">${className}</div>
            <div class="pred-bar">
                <div class="pred-fill" style="width: ${probability * 100}%"></div>
            </div>
            <div class="pred-value">${(probability * 100).toFixed(2)}%</div>
        `;
        
        allPredictionsDiv.appendChild(predItem);
    });

    // Show results section with animation
    resultsSection.style.display = 'block';
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function showError(message) {
    errorMessage.textContent = '⚠️ ' + message;
    errorMessage.style.display = 'block';
    resultsSection.style.display = 'none';
    
    // Scroll to error
    errorMessage.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function hideError() {
    errorMessage.style.display = 'none';
}
