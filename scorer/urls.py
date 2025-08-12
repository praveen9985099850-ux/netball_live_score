from django.urls import path
from . import views

app_name = 'scorer'

urlpatterns = [
    path('matches/', views.scorer_match_list, name='match_list'),
    path('match/<int:match_id>/', views.score_match, name='score_match'),
]
