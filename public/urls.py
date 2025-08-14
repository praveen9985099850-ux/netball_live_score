from django.urls import path
from . import views

app_name = 'public'

urlpatterns = [
    path('', views.match_list, name='match_list'),
    path('match/<int:match_id>/', views.scoreboard, name='scoreboard'),
    path('match/<int:match_id>/score/', views.scoreboard_score, name='scoreboard_score'),
    path('match/<int:match_id>/quarter/', views.scoreboard_quarter, name='scoreboard_quarter'),
    path('match/<int:match_id>/player_stats/', views.scoreboard_player_stats, name='scoreboard_player_stats'),
]
