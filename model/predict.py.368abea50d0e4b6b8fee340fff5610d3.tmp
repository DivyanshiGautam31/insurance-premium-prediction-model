import pickle
import os
import pandas as pd

#import ml model
#absolute path use kiya h taaki app kisi bhi directory se run ho, model.pkl hamesha mil jaye
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')
with open(MODEL_PATH,'rb') as f:#read binary mode as this is a binary file
    model = pickle.load(f)

#it comes from a mlflow jese software se, mlflow me model registry bolkr ek component hota h wo track krta h model ka konsa version h
MODEL_VERSION = "1.0.0"    #fihal manually

#get class labels from model(important for matching probablities to class names)
class_labels = model.classes_.tolist()

def predict_output(user_input:dict):

    df = pd.DataFrame([user_input]) #hmne yha ye nhi btaya ki kitne rows chahiye dataframe me toh hme list me bhejna padega dictionary ko
    
    predicted_class = model.predict(df)[0]

    #get probablities for all classes
    probabilities = model.predict_proba(df)[0]
    confidence = max(probabilities)

    #create mapping : {class_name: probability}
    class_probs = dict(zip(class_labels, map(lambda p: round(p,4), probabilities)))

    
    return {
        'predicted_category': predicted_class,
        'confidence': round(confidence, 4),
        'class_probabilities': class_probs
    }
