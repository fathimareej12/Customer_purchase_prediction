import pandas as pd

def classify_features(data:pd.DataFrame):

    numerical_features = data.select_dtypes(
        include=['int64','float64']).columns.tolist()
    numerical_features.remove('customer_id')
    numerical_features.remove('purchase')

    categorical_features = data.select_dtypes(
        include=['object']).columns.tolist()
    if 'purchase_label' in categorical_features:
        categorical_features.remove('purchase_label')

    target = 'purchase_label'

    return(numerical_features,categorical_features,target)


 

def main():
    from components.data_ingestion import load_data
    data=load_data()
    classify_features(data)

if __name__ == '__main__':
    main()