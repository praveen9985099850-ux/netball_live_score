from django.urls import path
from . import views

app_name = 'public'

urlpatterns = [
    path('', views.match_list, name='match_list'),
    path('match/<int:match_id>/', views.scoreboard, name='scoreboard'),
]
