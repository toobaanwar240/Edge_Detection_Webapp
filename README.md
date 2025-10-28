
# Edge Detection Playground

A modern **Streamlit web app** that allows users to explore different **edge detection algorithms** including **Sobel**, **Laplacian**, and **Canny** in an interactive way.  
Users can upload an image, tweak algorithm parameters, and visualize the resulting edges in real-time.

---

## Project Description

This application provides a hands-on experience with popular edge detection methods in computer vision.  
It is designed for students, developers, and researchers who want to understand how parameter adjustments (like thresholds and kernel size) affect edge-detected outputs.

**Key Algorithms Implemented:**
- **Canny Edge Detection** – using Gaussian blur, lower/upper thresholds, and gradient magnitude.
- **Sobel Operator** – computes edges along X, Y, or both directions.
- **Laplacian Operator** – detects all edge orientations simultaneously.

---

##  Features

- Upload any image (JPG, PNG, JPEG)
- Real-time preview of results
- **Parameter controls** for each algorithm
  - Canny: blur size, lower & upper thresholds
  - Sobel: kernel size & axis direction (X / Y / both)
  - Laplacian: kernel size & scaling
- **Side-by-side comparison** of original and edge-detected image
- Clean and interactive UI built with Streamlit

---

## Setup & Installation

### Clone the repository
```bash
git clone https://github.com/toobaanwar240/Edge_Detection_Webapp.git
cd Edge_Detection_Webapp
```
### Create a virtual environment 
```bash
**Windows**
python -m venv venv
venv\Scripts\activate

**MacBook**
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run the application
```bash
streamlit run edge_detection.py
```

## Screenshot
### Sobel Edge Detection
<img width="1366" height="768" alt="sobel_edge_detection" src="https://github.com/user-attachments/assets/88d0b34c-b045-4c69-9240-0a64c9d37aa7" />

### Laplacian Edge Detection
<img width="1366" height="768" alt="laplacian_edge_detection" src="https://github.com/user-attachments/assets/44a9a2ee-29ab-487f-b828-0d87ae0ec491" />

### Canny Edge Detection
<img width="1366" height="768" alt="canny_edge_detection" src="https://github.com/user-attachments/assets/ec450786-0f53-4f5b-bea0-743cac0c95c5" />

