import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("Edge Detection Playground")

st.sidebar.header("Upload & Settings")

#  Upload Section 
uploaded_file = st.sidebar.file_uploader("Upload an Image", type=["jpg", "jpeg", "png", "bmp"])
if uploaded_file is not None:
    image = np.array(Image.open(uploaded_file))
    st.sidebar.success("Image uploaded successfully")
else:
    st.warning("Please upload an image to continue.")
    st.stop()

# Algorithm Selection
algorithm = st.sidebar.radio("Select Edge Detection Algorithm", ["Sobel", "Laplacian", "Canny"])

# Parameter Controls
st.sidebar.subheader("Adjust Parameters")

#Algorithm-specific parameters
if algorithm == "Canny":
    lower_thresh = st.sidebar.slider("Lower Threshold", 0, 255, 50)
    upper_thresh = st.sidebar.slider("Upper Threshold", 0, 255, 150)
    kernel_size = st.sidebar.select_slider("Kernel Size (odd)", options=[3, 5, 7], value=3)
    sigma = st.sidebar.slider("Sigma (Gaussian Blur)", 0.0, 3.0, 1.0)
elif algorithm == "Sobel":
    kernel_size = st.sidebar.select_slider("Kernel Size (odd)", options=[3, 5, 7], value=3)
    direction = st.sidebar.radio("Gradient Direction", ["X", "Y", "Both"])
elif algorithm == "Laplacian":
    kernel_size = st.sidebar.select_slider("Kernel Size (odd)", options=[1, 3, 5, 7], value=3)


gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
# Edge Detection Processing
if algorithm == "Canny":
    blurred = cv2.GaussianBlur(gray, (kernel_size, kernel_size), sigma)
    edges = cv2.Canny(blurred, lower_thresh, upper_thresh)
    
elif algorithm == "Sobel":
    if direction == "X":
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=kernel_size)
        edges = cv2.convertScaleAbs(sobelx)

    elif direction == "Y":
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=kernel_size)
        edges = cv2.convertScaleAbs(sobely)

    else: 
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=kernel_size)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=kernel_size)
        sobel_combined = cv2.magnitude(sobelx, sobely)  
        edges = cv2.convertScaleAbs(sobel_combined)

elif algorithm == "Laplacian":
    apply_blur = st.sidebar.checkbox("Apply Gaussian Blur before filtering", value=True)
    edges = cv2.Laplacian(gray, cv2.CV_64F, ksize=kernel_size)
    edges = cv2.convertScaleAbs(edges)

# Layout (Side-by-side images)
col1, col2 = st.columns(2)

with col1:
    st.markdown("Input Image")
    st.image(image, use_container_width=True)

with col2:
    st.markdown(f"{algorithm} Edge Detection")
    st.image(edges, use_container_width=True)

st.success(f"{algorithm} edge detection applied successfully!")
