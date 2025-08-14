from django.contrib import admin
from .models import Team, Player, Match, PlayerStat

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('name', 'team')
    list_filter = ('team',)

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('home_team', 'away_team', 'home_score', 'away_score', 'is_completed')
    list_filter = ('is_completed',)

@admin.register(PlayerStat)
class PlayerStatAdmin(admin.ModelAdmin):
    list_display = ('player', 'match', 'goals', 'assists', 'intercepts', 'turnovers')
    list_filter = ('match',)
