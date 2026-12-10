from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC

def get_model():
    models={
        'Logistic Regression':LogisticRegression(random_state=42,
                                                 max_iter=1000),
        'SVC':SVC(random_state=42,),

        'Random Forest':RandomForestClassifier(random_state=42,)
    }
    return models

def get_main():
    models=get_model()
    print('Available models:')
    for model_name in models:
        print(model_name)

if __name__=='__main__':
    get_main()
