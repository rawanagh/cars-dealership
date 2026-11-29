import logging
import json
from pathlib import Path

from django.http import JsonResponse
from django.shortcuts import render
from django.contrib.auth import login, authenticate, logout
from django.views.decorators.csrf import csrf_exempt

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "database" / "data"


@csrf_exempt
def login_user(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=405)

    data = json.loads(request.body)
    data["dealership"] = int(data["dealership"])
    username = data.get("userName")
    password = data.get("password")

    user = authenticate(username=username, password=password)

    if user is not None:
        login(request, user)
        return JsonResponse({
            "userName": username,
            "status": "Authenticated"
        })

    return JsonResponse({
        "userName": username,
        "status": "Invalid credentials"
    }, status=401)


def logout_request(request):
    logout(request)
    return JsonResponse({"status": "Logged out"})


def get_dealerships(request):
    with open(DATA_DIR / "dealerships.json", encoding="utf-8") as f:
        dealers = json.load(f)["dealerships"]

    return render(request, "Dealers.html", {"dealers": dealers})


def dealer_details(request, dealer_id):
    with open(DATA_DIR / "dealerships.json", encoding="utf-8") as f:
        dealers = json.load(f)["dealerships"]

    dealer = next(
        (d for d in dealers if d["id"] == dealer_id),
        None
    )

    if dealer is None:
        return JsonResponse({"error": "Dealer not found"}, status=404)

    with open(DATA_DIR / "reviews.json", encoding="utf-8") as f:
        all_reviews = json.load(f)["reviews"]

    reviews = [
        review for review in all_reviews
        if review["dealership"] == dealer_id
    ]

    return render(request, "DealerDetails.html", {
        "dealer": dealer,
        "reviews": reviews
    })

def get_dealers_by_state(request, state):
    with open(DATA_DIR / "dealerships.json", encoding="utf-8") as f:
        dealers = json.load(f)["dealerships"]

    filtered_dealers = [
        dealer for dealer in dealers
        if dealer["state"].lower() == state.lower()
    ]

    return render(request, "Dealers.html", {
        "dealers": filtered_dealers,
        "selected_state": state
    })

def get_dealer_api(request, dealer_id):
    with open(DATA_DIR / "dealerships.json", encoding="utf-8") as f:
        dealers = json.load(f)["dealerships"]
    dealer = next((d for d in dealers if d["id"] == dealer_id), None)
    if dealer is None:
        return JsonResponse({"status": 404, "dealer": []}, status=404)
    return JsonResponse({"status": 200, "dealer": [dealer]})


def get_cars(request):
    with open(DATA_DIR / "car_records.json", encoding="utf-8") as f:
        cars = json.load(f)["cars"]
    models = [{"CarMake": c["make"], "CarModel": c["model"]}
              for c in cars]
    return JsonResponse({"status": 200, "CarModels": models})


@csrf_exempt
def add_review(request):
    if request.method != "POST":
        return JsonResponse({"status": 405}, status=405)
    data = json.loads(request.body)
    data["dealership"] = int(data["dealership"])
    with open(DATA_DIR / "reviews.json", encoding="utf-8") as f:
        reviews = json.load(f)
    reviews["reviews"].append(data)
    with open(DATA_DIR / "reviews.json", "w", encoding="utf-8") as f:
        json.dump(reviews, f, indent=2)
    return JsonResponse({"status": 200})
