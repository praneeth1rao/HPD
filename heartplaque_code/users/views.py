from django.shortcuts import render

# Create your views here.
from ast import alias
from concurrent.futures import process
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, HttpResponse
from django.contrib import messages


from .forms import UserRegistrationForm
from .models import UserRegistrationModel
from django.conf import settings
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.ticker as plticker
import datetime as dt
from sklearn import preprocessing, metrics
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LinearRegression
from sklearn import metrics
from sklearn.metrics import classification_report


# Create your views here.

def UserRegisterActions(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            print('Data is Valid')
            form.save()
            messages.success(request, 'You have been successfully registered')
            form = UserRegistrationForm()
            return render(request, 'UserRegistrations.html', {'form': form})
        else:
            messages.success(request, 'Email or Mobile Already Existed')
            print("Invalid form")
    else:
        form = UserRegistrationForm()
    return render(request, 'UserRegistrations.html', {'form': form})

def UserLoginCheck(request):
    if request.method == "POST":
        loginid = request.POST.get('loginid', '').strip()
        pswd = request.POST.get('pswd', '').strip()
        print("Login Attempt: ID =", loginid, "Password =", pswd)

        try:
            check = UserRegistrationModel.objects.get(loginid=loginid, password=pswd)
            print("User Found:", check.loginid, "Status:", check.status)

            if check.status.lower() == "activated":
                request.session['id'] = check.id
                request.session['loggeduser'] = check.name
                request.session['loginid'] = loginid
                request.session['email'] = check.email
                print("Login Successful")
                return render(request, 'users/UserHomePage.html', {})
            else:
                messages.success(request, 'Your Account is not activated.')
                print("Account not activated")
        except UserRegistrationModel.DoesNotExist:
            print("No matching user found.")
            messages.success(request, 'Invalid Login ID or Password.')

    return render(request, 'UserLogin.html')





def UserHome(request):
    return render(request, 'users/UserHomePage.html', {})

from django.conf import settings
from pathlib import Path

BASE_DIR = Path(settings.BASE_DIR)  # Make sure BASE_DIR is a Path object

import os
import pandas as pd
from django.conf import settings
from django.shortcuts import render

def DatasetView(request):
    # Ensure BASE_DIR is properly used from settings
    dataset_path = os.path.join(settings.BASE_DIR, 'media', 'heart_disease_health_indicators_BRFSS2015.csv')
    
    # Load CSV and convert to HTML with ID for DataTables
    if os.path.exists(dataset_path):
        df = pd.read_csv(dataset_path,nrows=100)
        df_html = df.to_html(classes='display', table_id="datasetTable", index=False)
    else:
        df_html = "<p style='color:red;'>Dataset not found at path: {}</p>".format(dataset_path)

    return render(request, 'users/viewdataset.html', {'data': df_html})



import os
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from django.shortcuts import render
from django.conf import settings
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
from xgboost import XGBRegressor

from .forms import PredictionForm

import os
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from django.shortcuts import render
from django.conf import settings
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib

def heart_disease_training(request):
    BASE_DIR = settings.BASE_DIR
    MEDIA_ROOT = settings.MEDIA_ROOT
    MEDIA_URL = settings.MEDIA_URL

    MODEL_DIR = os.path.join(MEDIA_ROOT, 'models')
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Load features
    features_path = os.path.join(MODEL_DIR, 'features.pkl')
    if os.path.exists(features_path):
        selected_features = joblib.load(features_path)
    else:
        selected_features = ['HighBP', 'HighChol', 'BMI', 'Smoker', 'Diabetes',
                             'Age', 'Sex', 'PhysActivity', 'GenHlth', 'Stroke']

    # Dataset path
    dataset_path = os.path.join(MEDIA_ROOT, 'heart_disease_health_indicators_BRFSS2015.csv')
    df = pd.read_csv(dataset_path)

    X = df[selected_features]
    y = df['HeartDiseaseorAttack']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, stratify=y, test_size=0.2, random_state=42)

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    nb_model = GaussianNB()
    svm_model = LinearSVC(C=0.5, max_iter=10000)

    results = {}

    # Naive Bayes
    nb_model.fit(X_train_scaled, y_train)
    nb_preds = nb_model.predict(X_test_scaled)
    nb_acc = accuracy_score(y_test, nb_preds)

    results['Naive Bayes'] = {
        'accuracy': f"{nb_acc * 100:.2f}%",
        'confusion_matrix': confusion_matrix(y_test, nb_preds).tolist()
    }

    # LinearSVC
    svm_model.fit(X_train_scaled, y_train)
    svm_preds = svm_model.predict(X_test_scaled)
    svm_acc = accuracy_score(y_test, svm_preds)

    results['LSSVM'] = {
        'accuracy': f"{svm_acc * 100:.2f}%",
        'confusion_matrix': confusion_matrix(y_test, svm_preds).tolist()
    }

    # Save model accuracies
    model_accuracies = {
        'Naive Bayes': nb_acc,
        'LSSVM': svm_acc
    }
    joblib.dump(model_accuracies, os.path.join(MODEL_DIR, 'model_accuracies.pkl'))

    # Plot accuracy
    plt.figure(figsize=(10, 5))
    plt.plot([nb_acc] * 10, label='Naive Bayes', marker='o')
    plt.plot([svm_acc] * 10, label='LSSVM (Linear SVM)', marker='s')
    plt.title('Simulated Test Accuracy over 10 Epochs')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.grid(True)
    plt.legend()

    acc_plot_path = os.path.join(MODEL_DIR, 'accuracy_plot.png')
    plt.savefig(acc_plot_path)
    plt.close()

    # Save models and scaler
    joblib.dump(nb_model, os.path.join(MODEL_DIR, 'naive_bayes_model.pkl'))
    joblib.dump(svm_model, os.path.join(MODEL_DIR, 'lssvm_model.pkl'))
    joblib.dump(scaler, os.path.join(MODEL_DIR, 'scaler.pkl'))
    joblib.dump(selected_features, features_path)

    return render(request, 'users/training.html', {
        'results': results,
        'accuracy_plot': MEDIA_URL + 'models/accuracy_plot.png'
    })

import os
import joblib
import pandas as pd
from django.shortcuts import render
from django.conf import settings
from .forms import PredictionForm

MODEL_DIR = os.path.join(settings.MEDIA_ROOT, 'models')

def prediction(request):
    result = None
    model_used = None
    error = None

    if request.method == 'POST':
        form = PredictionForm(request.POST)
        print("Form is valid:", form.is_valid())
        print("Form errors:", form.errors)
        if form.is_valid():
            try:
                selected_features = joblib.load(os.path.join(MODEL_DIR, 'features.pkl'))
                nb_model = joblib.load(os.path.join(MODEL_DIR, 'naive_bayes_model.pkl'))
                svm_model = joblib.load(os.path.join(MODEL_DIR, 'lssvm_model.pkl'))
                scaler = joblib.load(os.path.join(MODEL_DIR, 'scaler.pkl'))
                model_accuracies = joblib.load(os.path.join(MODEL_DIR, 'model_accuracies.pkl'))

                model_used = 'Naive Bayes' if model_accuracies['Naive Bayes'] > model_accuracies['LSSVM'] else 'LSSVM'
                selected_model = nb_model if model_used == 'Naive Bayes' else svm_model

                input_data = {feat: [form.cleaned_data[feat]] for feat in selected_features}
                input_df = pd.DataFrame(input_data)

                X_scaled = scaler.transform(input_df)
                pred = selected_model.predict(X_scaled)[0]

                result = "Heart Plaque Detected" if pred == 1 else "No Heart Plaque"
            except Exception as e:
                error = f"Prediction error: {str(e)}"
        else:
            error = "Form validation failed. Please check your inputs."
    else:
        form = PredictionForm()

    return render(request, 'users/prediction.html', {
        'form': form,
        'result': result,
        'model_used': model_used,
        'error': error,
        'form_errors': form.errors if request.method == 'POST' else None,
    })
