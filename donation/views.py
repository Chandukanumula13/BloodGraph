from django.shortcuts import render

from .queries import (
    get_available_donors,
    get_blood_requests,
    get_request_matches,
    get_donation_history,
)


def home(request):
    return render(request, "donation/home.html")


def donor_search(request):

    blood_group = request.GET.get("blood_group", "").strip()
    city = request.GET.get("city", "").strip()

    donors = []
    error = None

    try:
        donors = get_available_donors(
            blood_group=blood_group or None,
            city=city or None,
        )
    except Exception:
        error = (
            "Unable to connect to the blood donation database. "
            "Please try again later."
        )

    context = {
        "donors": donors,
        "blood_group": blood_group,
        "city": city,
        "error": error,
    }

    return render(
        request,
        "donation/donor_search.html",
        context,
    )


def blood_requests(request):

    requests = []
    error = None

    try:
        requests = get_blood_requests()
    except Exception:
        error = (
            "Unable to load blood requests. "
            "Please try again later."
        )

    return render(
        request,
        "donation/blood_requests.html",
        {
            "requests": requests,
            "error": error,
        },
    )


def request_matches(request, request_id):

    matches = []
    error = None

    try:
        matches = get_request_matches(request_id)
    except Exception:
        error = (
            "Unable to find matching donors. "
            "Please check the request ID."
        )

    return render(
        request,
        "donation/request_matches.html",
        {
            "matches": matches,
            "request_id": request_id,
            "error": error,
        },
    )


def donation_history(request, donor_id):

    history = []
    error = None

    try:
        history = get_donation_history(donor_id)
    except Exception:
        error = (
            "Unable to load donation history. "
            "Please check the donor ID."
        )

    return render(
        request,
        "donation/donation_history.html",
        {
            "history": history,
            "donor_id": donor_id,
            "error": error,
        },
    )