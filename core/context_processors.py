from core.models import UserNotification

def user_notifications(request):
    if request.user.is_authenticated:
        notifications = UserNotification.objects.filter(user=request.user)
        unread_count = notifications.filter(is_read=False).count()
        recent_notifications = notifications[:5]
        return {
            'unread_notification_count': unread_count,
            'recent_notifications': recent_notifications,
        }
    return {
        'unread_notification_count': 0,
        'recent_notifications': [],
    }
