# import librairies

import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import,imageOps

#load trained CNN model

model =tf.keras.models.load_model("mnist_cnn.keras")
#create webapplication
st.title("MNIST Digit Classifier")
st.write("Upload a handwritten digit image")

#Upload image
upload_file =st.file_uploader(
    "Upload Image",
    type=["jpg","jpeg","png"]

)

#process upload image

if upload_file is not Non:
  image = image.open(upload_file).convert("L")
  st.image(image,caption="Uploaded Image")
  image= image.resize((28,28))

  #convert image to array
image_array = 255-image_array

#normalize image

image_array=image_arrry/255.0

#reshape image
image_array=image_array.reshape(1,28,28,1)

#predict image

prediction=model.predict(image_array)
predict_digit=np.argmax(prediction)*100

#display result

st.success(f"Predict Digit: {predict_digit}")

st.write(f"Confidence: {Confidence:.2f}%")
