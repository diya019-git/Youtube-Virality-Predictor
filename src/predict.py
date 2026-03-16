import pickle
import numpy as np

# load trained model
model = pickle.load(open("model/virality_model.pkl", "rb"))

def predict_viral(data):
    features = np.array([
        data.likes,
        data.comment_count,
        data.title_length,
        data.tag_count,
        data.publish_hour
    ]).reshape(1, -1)

    prediction = model.predict(features)[0]

    return int(prediction)

