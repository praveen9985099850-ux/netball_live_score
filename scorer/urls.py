from django.urls import path
from . import views

app_name = 'scorer'

urlpatterns = [
    path('matches/', views.scorer_match_list, name='match_list'),
    path('match/<int:match_id>/', views.score_match, name='score_match'),
    path('match/<int:match_id>/update_score/<str:team>/<str:action>/', views.update_score, name='update_score'),
    path('match/<int:match_id>/update_quarter/<str:action>/', views.update_quarter, name='update_quarter'),
    path('match/<int:match_id>/player/<int:player_id>/update_stat/<str:stat_name>/', views.update_player_stat, name='update_player_stat'),
]
