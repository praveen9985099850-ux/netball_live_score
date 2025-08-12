from django.test import TestCase, Client
from django.urls import reverse
from .models import Team, Player, Match, PlayerStat

class PublicViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.team1 = Team.objects.create(name='Test Team 1')
        self.team2 = Team.objects.create(name='Test Team 2')
        self.player1 = Player.objects.create(name='Test Player 1', team=self.team1)
        self.match = Match.objects.create(home_team=self.team1, away_team=self.team2)
        self.player_stat = PlayerStat.objects.create(player=self.player1, match=self.match, goals=10)

    def test_match_list_view(self):
        response = self.client.get(reverse('public:match_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.match.home_team.name)
        self.assertContains(response, self.match.away_team.name)

    def test_scoreboard_view(self):
        response = self.client.get(reverse('public:scoreboard', args=[self.match.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.match.home_team.name)
        self.assertContains(response, self.match.away_team.name)
        self.assertContains(response, self.player1.name)
        self.assertContains(response, str(self.player_stat.goals))
