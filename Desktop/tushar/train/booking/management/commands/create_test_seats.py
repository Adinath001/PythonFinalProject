from django.core.management.base import BaseCommand
from booking.models import Train, Coach, Seat, BERTH_CHOICES, CLASS_CHOICES
from django.db.models import Max


class Command(BaseCommand):
    help = 'Create test seats for coaches if they don\'t have any'

    def handle(self, *args, **options):
        trains = Train.objects.all()
        
        for train in trains:
            coaches = train.coaches.all()
            
            for coach in coaches:
                # Check if seats already exist
                if coach.seats.exists():
                    self.stdout.write(
                        self.style.SUCCESS(
                            f'Coach {coach} already has {coach.seats.count()} seats. Skipping...'
                        )
                    )
                    continue
                
                # Create seats for this coach
                berth_types = ['LB', 'MB', 'UB']
                seats_per_row = 6  # Typical Indian train layout
                num_rows = 12
                
                created_count = 0
                for row_num in range(1, num_rows + 1):
                    for seat_idx in range(1, seats_per_row + 1):
                        berth = berth_types[(seat_idx - 1) % len(berth_types)]
                        seat_number = f"{row_num}{chr(64 + seat_idx)}"  # 1A, 1B, 1C, etc.
                        
                        Seat.objects.create(
                            coach=coach,
                            seat_number=seat_number,
                            row_number=row_num,
                            berth_type=berth,
                            class_type=coach.class_type,
                            status='A'
                        )
                        created_count += 1
                
                self.stdout.write(
                    self.style.SUCCESS(
                        f'Created {created_count} seats for Coach {coach}'
                    )
                )
        
        self.stdout.write(
            self.style.SUCCESS('Test seats created successfully!')
        )
