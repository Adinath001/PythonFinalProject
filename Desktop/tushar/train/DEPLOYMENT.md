# Railway Ticket Booking - Deployment Guide

## Production Deployment Checklist

### 1. Security Settings
- [ ] Set `DEBUG=False` in `.env`
- [ ] Generate secure `SECRET_KEY`: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`
- [ ] Update `ALLOWED_HOSTS` with your domain
- [ ] Enable HTTPS/SSL certificate
- [ ] Set `SECURE_SSL_REDIRECT=True`
- [ ] Set `SESSION_COOKIE_SECURE=True`
- [ ] Set `CSRF_COOKIE_SECURE=True`

### 2. Database
- [ ] Use PostgreSQL instead of SQLite
- [ ] Create separate DB user with limited permissions
- [ ] Run backups regularly
- [ ] Update `DATABASES` in settings.py

### 3. Static Files
```powershell
python manage.py collectstatic --noinput
```

### 4. Install & Configure Gunicorn
```powershell
pip install gunicorn
gunicorn RailwayTicketBooking.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

### 5. Configure Nginx (Reverse Proxy)
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location /static/ {
        alias /path/to/static/;
    }
    
    location /media/ {
        alias /path/to/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### 6. Email Configuration
- [ ] Set up email provider (Gmail, SendGrid, etc.)
- [ ] Update `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` in `.env`
- [ ] Test email sending: `python manage.py shell`
  ```python
  from django.core.mail import send_mail
  send_mail('Test', 'Body', 'from@example.com', ['to@example.com'])
  ```

### 7. Razorpay Integration
- [ ] Get Razorpay API keys from https://dashboard.razorpay.com
- [ ] Add `RAZORPAY_KEY` and `RAZORPAY_SECRET` to `.env`
- [ ] Implement webhook handler for payment verification
- [ ] Test with Razorpay test keys first

### 8. Background Tasks (Optional)
For lock expiry and notifications, set up Celery:
```powershell
pip install celery redis
```

Run Celery worker:
```powershell
celery -A RailwayTicketBooking worker -l info
```

### 9. Monitoring & Logging
- [ ] Enable error logging
- [ ] Monitor server resources
- [ ] Set up uptime monitoring
- [ ] Configure email alerts for errors

### 10. Testing
```powershell
python manage.py test booking
```

---

## Environment Variables (.env)

```
# Django
SECRET_KEY=your-secure-random-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database
DB_ENGINE=django.db.backends.postgresql
DB_NAME=railway_booking
DB_USER=postgres_user
DB_PASSWORD=postgres_password
DB_HOST=localhost
DB_PORT=5432

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-email-password
DEFAULT_FROM_EMAIL=noreply@yourdomain.com

# Razorpay
RAZORPAY_KEY=rzp_live_xxxxxxxxx
RAZORPAY_SECRET=xxxxxxxxxxxxxxxxx

# Security
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
SECURE_HSTS_SECONDS=31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS=True
```

---

## Post-Deployment

1. Run migrations on production DB:
   ```powershell
   python manage.py migrate --database=production
   ```

2. Create superuser:
   ```powershell
   python manage.py createsuperuser
   ```

3. Set up scheduled task for lock expiry (cron):
   ```
   */30 * * * * cd /path/to/app && python manage.py release_seat_locks --minutes=15
   ```

4. Test the live site thoroughly before announcing
