from django.shortcuts import render, get_object_or_404
from .models import Match, PlayerStat

def match_list(request):
    matches = Match.objects.all()
    return render(request, 'public/match_list.html', {'matches': matches})

def scoreboard(request, match_id):
    match = get_object_or_404(Match, pk=match_id)
    player_stats = PlayerStat.objects.filter(match=match)
    return render(request, 'public/scoreboard.html', {'match': match, 'player_stats': player_stats})

def scoreboard_score(request, match_id):
    match = get_object_or_404(Match, pk=match_id)
    return render(request, 'public/partials/_scoreboard_score.html', {'match': match})

def scoreboard_quarter(request, match_id):
    match = get_object_or_404(Match, pk=match_id)
    return render(request, 'public/partials/_scoreboard_quarter.html', {'match': match})

def scoreboard_player_stats(request, match_id):
    match = get_object_or_404(Match, pk=match_id)
    player_stats = PlayerStat.objects.filter(match=match)
    return render(request, 'public/partials/_scoreboard_player_stats.html', {'player_stats': player_stats})
