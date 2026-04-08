from django.shortcuts import render
from django.conf import settings
import joblib


# Load the model on first request so Django commands don't fail if the file is missing.
_model = None


def get_model():
    global _model
    if _model is None:
        model_path = settings.BASE_DIR.parent.parent / "model" / "curequest_model.pkl"
        _model = joblib.load(model_path)
    return _model

def home(request):
    if request.method == "POST":
        raw_fever = request.POST.get("fever", "").strip()
        raw_cough = request.POST.get("cough", "").strip()
        raw_headache = request.POST.get("headache", "").strip()

        valid_values = {"0", "1"}
        if (
            raw_fever not in valid_values
            or raw_cough not in valid_values
            or raw_headache not in valid_values
        ):
            return render(
                request,
                "index.html",
                {"error": "Please enter only 0 or 1 for all symptoms."},
            )

        fever = int(raw_fever)
        cough = int(raw_cough)
        headache = int(raw_headache)

        prediction = get_model().predict([[fever, cough, headache]])

        return render(request, "index.html", {"result": prediction[0]})

    return render(request, "index.html")