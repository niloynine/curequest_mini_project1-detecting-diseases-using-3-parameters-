# CureQuest Mini Project

A machine learning powered Django web app that predicts a likely disease using three binary symptoms:

- fever (0 or 1)
- cough (0 or 1)
- headache (0 or 1)

The project combines:

- a training notebook for model creation
- a saved scikit-learn model artifact
- a Django frontend for prediction

## Live App Preview

The app form and prediction output:

demo video: https://drive.google.com/file/d/1dTWmYa70vUPUcUxVNynYCkqhWgVfIeni/view?usp=sharing
demo screenshots:
https://drive.google.com/file/d/1SxnPNzuQ1X4V34Z4sjQWQOGjidfHIQwd/view?usp=sharing
https://drive.google.com/file/d/1PbWWqgKDBDorh525uecKaGZD21FGSoCeR_/view?usp=sharing


Note: place your screenshot file at docs/images/ui-preview.png to render this image on GitHub.

## Project Structure

```text
CureQuest-ml/
├─ backend/
│  └─ curequest/
│     ├─ manage.py
│     ├─ curequest/
│     │  ├─ settings.py
│     │  └─ urls.py
│     └─ diagnosis/
│        └─ views.py
├─ data/
│  └─ dataset.csv
├─ model/
│  └─ curequest_model.pkl
├─ templates/
│  └─ index.html
├─ train.ipynb
└─ requirements.txt
```

## Features

- trains a classifier from data/dataset.csv
- saves trained model to model/curequest_model.pkl
- loads model lazily in Django view for safer startup
- validates user input (only 0 or 1 accepted)
- predicts disease from three symptom values

## Tech Stack

- Python 3.13
- pandas
- scikit-learn
- joblib
- Django 6
- Jupyter Notebook

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/niloynine/curequest_mini_project1-detecting-diseases-using-3-parameters-.git
cd curequest_mini_project1-detecting-diseases-using-3-parameters-
```

### 2. Create and activate virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Train model (if needed)

Open train.ipynb and run all cells. This generates:

- model/curequest_model.pkl

### 5. Run Django migrations

```bash
cd backend/curequest
python manage.py migrate
```

### 6. Start server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/

## How Prediction Works

1. User submits fever, cough, headache as 0 or 1.
2. Django view validates all inputs.
3. Saved model predicts disease label.
4. Result is shown in the same page.

## Input Rules

- Allowed values: 0 or 1 only
- If invalid values are submitted, an error message is shown

## Important Files

- backend/curequest/diagnosis/views.py: prediction logic and input validation
- backend/curequest/curequest/settings.py: template path and app registration
- templates/index.html: input form and result rendering
- model/curequest_model.pkl: trained model artifact
- train.ipynb: model training notebook

## GitHub Push Guide

If you are pushing first time:

```bash
git init
git branch -M main
git add .
git commit -m "Initial CureQuest ML + Django setup"
git remote add origin https://github.com/niloynine/curequest_mini_project1-detecting-diseases-using-3-parameters-.git
git push -u origin main
```

If remote has existing commits:

```bash
git pull origin main --rebase --allow-unrelated-histories
git push -u origin main
```

## Future Improvements

- add confidence score in prediction output
- improve frontend styling and responsiveness
- add model metrics section in UI
- add unit tests for view validation

## License

This project is for educational purposes.
