from django.core.management.base import BaseCommand
from public.models import Team, Player, Match

class Command(BaseCommand):
    help = 'Seeds the database with initial data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # Create teams
        team1, created = Team.objects.get_or_create(name='Swifts')
        team2, created = Team.objects.get_or_create(name='Vixens')

        # Create players for team 1
        for i in range(1, 8):
            Player.objects.get_or_create(name=f'Swift Player {i}', team=team1)

        # Create players for team 2
        for i in range(1, 8):
            Player.objects.get_or_create(name=f'Vixen Player {i}', team=team2)

        # Create a match
        Match.objects.get_or_create(
            home_team=team1,
            away_team=team2,
            defaults={'home_score': 0, 'away_score': 0, 'current_quarter': 1, 'is_completed': False}
        )

        self.stdout.write(self.style.SUCCESS('Data seeded successfully!'))
