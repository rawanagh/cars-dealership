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