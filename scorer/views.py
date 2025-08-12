from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from public.models import Match, Player, PlayerStat

@login_required
def scorer_match_list(request):
    matches = Match.objects.filter(is_completed=False)
    return render(request, 'scorer/match_list.html', {'matches': matches})

@login_required
def score_match(request, match_id):
    match = get_object_or_404(Match, pk=match_id)
    home_players = Player.objects.filter(team=match.home_team)
    away_players = Player.objects.filter(team=match.away_team)

    if request.method == 'POST':
        # Update scores
        match.home_score = request.POST.get('home_score', match.home_score)
        match.away_score = request.POST.get('away_score', match.away_score)
        match.current_quarter = request.POST.get('current_quarter', match.current_quarter)

        if 'complete_match' in request.POST:
            match.is_completed = True

        match.save()

        # Update player stats
        for player in home_players:
            stat, created = PlayerStat.objects.get_or_create(match=match, player=player)
            stat.goals = request.POST.get(f'goals_{player.id}', stat.goals)
            stat.assists = request.POST.get(f'assists_{player.id}', stat.assists)
            stat.intercepts = request.POST.get(f'intercepts_{player.id}', stat.intercepts)
            stat.turnovers = request.POST.get(f'turnovers_{player.id}', stat.turnovers)
            stat.save()

        for player in away_players:
            stat, created = PlayerStat.objects.get_or_create(match=match, player=player)
            stat.goals = request.POST.get(f'goals_{player.id}', stat.goals)
            stat.assists = request.POST.get(f'assists_{player.id}', stat.assists)
            stat.intercepts = request.POST.get(f'intercepts_{player.id}', stat.intercepts)
            stat.turnovers = request.POST.get(f'turnovers_{player.id}', stat.turnovers)
            stat.save()

        return redirect('scorer:score_match', match_id=match.id)

    player_stats = PlayerStat.objects.filter(match=match)
    stats_dict = {stat.player.id: stat for stat in player_stats}

    context = {
        'match': match,
        'home_players': home_players,
        'away_players': away_players,
        'stats_dict': stats_dict,
    }
    return render(request, 'scorer/score_match.html', context)
