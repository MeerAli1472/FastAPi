import pickle
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "../model.pkl")

# Load your pretrained model
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)
