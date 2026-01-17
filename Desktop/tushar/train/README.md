# Django Railway Ticket Booking System

A production-ready Django application for booking train tickets with IRCTC-style seat selection, PDF ticketing, and Razorpay payment integration ready.

## Features

✅ **User Management**
- User registration, login, logout
- Authentication required for booking
- Booking history per user

✅ **Train Search & Selection**
- Search by source, destination, travel date, class
- Multiple class options (Sleeper, 3AC, 2AC, 1AC)

✅ **IRCTC-Style Seat Selection**
- Coach-wise seat layout visualization
- Color-coded seat status: Green (Available), Blue (Selected), Red (Booked), Yellow (Locked)
- Multi-seat selection per booking
- Real-time seat locking to prevent double-booking
- Seat details: Coach, row, berth type (LB/MB/UB/SL/SU), class

✅ **Booking System**
- Multiple passenger support per booking
- Automatic unique PNR generation
- Fare calculation based on class & seats
- Transactional booking with race-condition prevention
- Booking cancellation with automatic seat release

✅ **Ticket Management**
- Downloadable PDF tickets with PNR, train details, passengers, fare breakdown
- Email/SMS booking confirmation hooks

✅ **Admin Panel**
- Manage trains, routes, coaches, seats, fares
- View & modify bookings & passengers

✅ **Modern UI**
- Bootstrap 5 responsive design
- Landing page with hero CTA
- Passenger details modal form
- Mobile-friendly navigation

---

## Installation

### 1. Create & Activate Virtual Environment
```powershell
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Configure Environment
Edit `.env`:
```
SECRET_KEY=your-django-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
RAZORPAY_KEY=your-key
RAZORPAY_SECRET=your-secret
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-password
```

### 4. Run Migrations
```powershell
python manage.py migrate
```

### 5. Create Superuser
```powershell
python manage.py createsuperuser
```

### 6. Run Server
```powershell
python manage.py runserver
```

Access: **http://127.0.0.1:8000/**

---

## Database Models

- **Route**: source, destination
- **Train**: number, name, route, image
- **Coach**: train, coach_number, class_type, capacity
- **Seat**: coach, seat_number, row_number, berth_type, class_type, status, locked_by, locked_at
- **Fare**: train, class_type, amount
- **Booking**: user, train, travel_date, pnr (unique, auto-generated), total_fare, status
- **Passenger**: booking, name, age, gender, seat, fare

---

## Key Features

### PNR Generation
- Format: `PNR` + `YYYYMMDD` + 6-char random hex
- Example: `PNR20260110ABC123`
- Unique via DB constraint

### Seat Locking
- User selects seat → `/api/seat/lock/` locks it
- Seat color changes to blue (selected)
- Modal appears for passenger details
- User submits → `/book/` creates Booking (transactional)
- Seats marked as booked → PDF generated & downloaded

### Payment Integration
Currently ready for Razorpay integration. To enable:
1. Create order via `/api/create-order/`
2. Show Razorpay checkout on frontend
3. User pays via Razorpay
4. Webhook at `/api/payment-webhook/` finalizes booking

### Email/SMS
Hooks in `signals.py` — configure email/SMS after booking created

---

## Admin Panel

1. Go to `/admin/`
2. Add routes, trains, coaches, seats, fares
3. Monitor bookings & passengers

---

## Running Tests

```powershell
python manage.py test booking
```

---

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/` | Landing |
| GET | `/search/` | Train search |
| GET | `/results/` | Search results |
| GET | `/train/<id>/seats/` | Seat selection |
| GET | `/api/train/<id>/seats/` | Seat layout JSON |
| POST | `/api/seat/lock/` | Lock/unlock seat |
| POST | `/book/` | Create booking |
| GET | `/booking/<id>/ticket/` | Download PDF |
| GET | `/history/` | User bookings |
| GET | `/cancel/<id>/` | Cancel booking |

---

**Version 1.0** | **Jan 2026**
