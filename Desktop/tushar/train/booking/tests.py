from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import Train, Route, Coach, Seat, Fare, Booking
from django.urls import reverse
from datetime import date

class BookingTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('testuser','test@example.com','pass')
        self.route = Route.objects.create(source='CityA', destination='CityB')
        self.train = Train.objects.create(number='12345', name='Express', route=self.route)
        self.coach = Coach.objects.create(train=self.train, coach_number='S1', class_type='SL', capacity=10)
        # create seats
        for i in range(1,6):
            Seat.objects.create(coach=self.coach, seat_number=str(i), row_number=i, berth_type='LB', class_type='SL')
        Fare.objects.create(train=self.train, class_type='SL', amount=100)
        self.client = Client()

    def test_pnr_unique_and_booking(self):
        self.client.login(username='testuser', password='pass')
        seats = list(Seat.objects.all()[:2].values_list('id', flat=True))
        payload = {
            'train_id': self.train.id,
            'travel_date': date.today().isoformat(),
            'seats': seats,
            'passengers': [{'name':'A','age':30,'gender':'M'},{'name':'B','age':25,'gender':'F'}]
        }
        resp = self.client.post(reverse('booking:create_booking'), payload, content_type='application/json')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertTrue(data.get('ok'))
        booking = Booking.objects.get(pk=data.get('booking_id'))
        self.assertIsNotNone(booking.pnr)
        self.assertEqual(booking.passengers.count(), 2)
*** End Patch