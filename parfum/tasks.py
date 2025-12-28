from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from django.core.mail import send_mail
from .models import Perfume

@shared_task
def check_perfume_status_5min():
    now = timezone.now()
    
    five_minutes_ago = now - timedelta(minutes=5)
    expired_short = Perfume.objects.filter(has_stock=False, updated_at__lte=five_minutes_ago)
    
    for perfume in expired_short:
        send_mail(
            subject=f'Perfume "{perfume.name}" is now inactive (5 min)',
            message=f'The perfume "{perfume.name}" from brand "{perfume.brand}" has been inactive for 5 minutes.',
            from_email='eldar6251@gmail.com',
            recipient_list=['liyev7773@gmail.com'],
        )
