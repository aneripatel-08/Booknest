import datetime
from .models import RentDetail

def update_overdue_rentals():
    """
    Checks active rentals and marks them OVERDUE if current date > end_date.
    Also manages book is_rented_out status.
    """
    today = datetime.date.today()
    active_rentals = RentDetail.objects.filter(status='ACTIVE')
    
    for rental in active_rentals:
        if today > rental.end_date:
            rental.status = 'OVERDUE'
            rental.save()
            
    return active_rentals.count()
