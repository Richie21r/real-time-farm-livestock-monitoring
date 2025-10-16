import tensorflow as tf
import cv2
import numpy as np

model = tf.keras.models.load_model('models/disease_detection_model.h5')

def detect_disease(image):
    image = cv2.resize(image, (224, 224))
    image = np.expand_dims(image, axis=0)
    image = image / 255.0
    prediction = model.predict(image)
    return prediction

vs = cv2.VideoCapture(0)

while True:
    ret, frame = vs.read()
    if not ret:
        break

    disease_prediction = detect_disease(frame)
    if disease_prediction[0] > 0.5:
        cv2.putText(frame, "Disease Detected!", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Disease Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

vs.release()
cv2.destroyAllWindows()