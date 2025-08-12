from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from public.models import Team, Player, Match, PlayerStat

class ScorerViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testscorer', password='password')
        self.team1 = Team.objects.create(name='Test Team 1')
        self.team2 = Team.objects.create(name='Test Team 2')
        self.player1 = Player.objects.create(name='Test Player 1', team=self.team1)
        self.match = Match.objects.create(home_team=self.team1, away_team=self.team2)

    def test_match_list_view_redirects_for_anonymous_user(self):
        response = self.client.get(reverse('scorer:match_list'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f'/accounts/login/?next=/scorer/matches/')

    def test_match_list_view_for_logged_in_user(self):
        self.client.login(username='testscorer', password='password')
        response = self.client.get(reverse('scorer:match_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.match.home_team.name)

    def test_score_match_view_redirects_for_anonymous_user(self):
        response = self.client.get(reverse('scorer:score_match', args=[self.match.id]))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f'/accounts/login/?next=/scorer/match/{self.match.id}/')

    def test_score_match_view_for_logged_in_user(self):
        self.client.login(username='testscorer', password='password')
        response = self.client.get(reverse('scorer:score_match', args=[self.match.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.match.home_team.name)

    def test_score_match_view_post(self):
        self.client.login(username='testscorer', password='password')
        post_data = {
            'home_score': '10',
            'away_score': '5',
            'current_quarter': '2',
            f'goals_{self.player1.id}': '3',
            f'assists_{self.player1.id}': '1',
            f'intercepts_{self.player1.id}': '2',
            f'turnovers_{self.player1.id}': '4',
        }
        response = self.client.post(reverse('scorer:score_match', args=[self.match.id]), data=post_data)

        self.assertEqual(response.status_code, 302) # Should redirect after POST

        # Check that the data was updated
        self.match.refresh_from_db()
        self.assertEqual(self.match.home_score, 10)
        self.assertEqual(self.match.away_score, 5)
        self.assertEqual(self.match.current_quarter, 2)

        stat = PlayerStat.objects.get(player=self.player1, match=self.match)
        self.assertEqual(stat.goals, 3)
        self.assertEqual(stat.assists, 1)
        self.assertEqual(stat.intercepts, 2)
        self.assertEqual(stat.turnovers, 4)
