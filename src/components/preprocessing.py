import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (StandardScaler,
    OneHotEncoder,LabelEncoder)
from config.paths import MODEL_PATH
from config.paths import DATA_PATH
from components.train_test_split import split_data
import joblib

def create_numerical_pipeline():
    return Pipeline(
        steps=[(
            'numerical scaler',
             StandardScaler(),
        ),
        ])

def create_categorical_pipeline():
    return Pipeline(
        steps=[(
            'Categorical Encoder',
             OneHotEncoder(),
        ),
        ])
def create_preprocessor(numerical,categorical):
    preprocessor=ColumnTransformer(
        transformers=[
            ('numerical',
             create_numerical_pipeline(),
             numerical),
            ('categorical',
             create_categorical_pipeline(),
             categorical),
        ])

    return preprocessor

def preprocess_data(
        X_train,X_test,
        numerical,categorical
):

    preprocessor=create_preprocessor(numerical,categorical)

    X_train_preprocessed=preprocessor.fit_transform(X_train)
    X_test_preprocessed=preprocessor.transform(X_test)
    print("are all values finite?")
    print(np.isfinite(X_test_preprocessed).all())
    joblib.dump(preprocessor,MODEL_PATH/'preprocessor.pkl')
    print(X_train.columns)
    return(X_train_preprocessed,X_test_preprocessed,preprocessor)



def encode_target(y_train,y_test):
    le=LabelEncoder()
    y_train=le.fit_transform(y_train)
    y_test=le.fit_transform(y_test)
    return(y_train,y_test)
    print(y_test)
