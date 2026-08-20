from django.urls import path

from . import views


urlpatterns = [

    path(
        "",
        views.home,
        name="home"
    ),

    path(
        "donors/",
        views.donor_search,
        name="donor_search"
    ),

    path(
        "requests/",
        views.blood_requests,
        name="blood_requests"
    ),

    path(
        "requests/<str:request_id>/matches/",
        views.request_matches,
        name="request_matches"
    ),

    path(
        "donors/<str:donor_id>/history/",
        views.donation_history,
        name="donation_history"
    ),
]