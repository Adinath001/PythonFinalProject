from django.core.management.base import BaseCommand
from django.utils import timezone
from booking.models import Seat
from datetime import timedelta

class Command(BaseCommand):
    help = 'Release seat locks older than specified minutes'

    def add_arguments(self, parser):
        parser.add_argument('--minutes', type=int, default=15, help='Lock expiry time in minutes')

    def handle(self, *args, **options):
        minutes = options['minutes']
        cutoff = timezone.now() - timedelta(minutes=minutes)
        
        # Find all locked seats older than cutoff
        old_locks = Seat.objects.filter(status='L', locked_at__lt=cutoff)
        count = old_locks.count()
        
        # Release them
        old_locks.update(status='A', locked_by=None, locked_at=None)
        
        self.stdout.write(f"Released {count} expired seat locks")
