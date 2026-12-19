 
from django.db import models
from django.conf import settings
from django.db.models import Q, F, Count
 
 
class EventManager(models.Manager):
 
    def active_with_details(self):
        return self.get_queryset().filter(
            is_active=True
        ).select_related(
            'category', 'organizer'
        ).prefetch_related('attendees')
 
    def affordable_or_webdev(self):
        return self.get_queryset().filter(
            Q(price__lt=50) | Q(category__slug='webdev')
        )
 
    def over_capacity(self):
        return self.get_queryset().annotate(
            attendee_count=Count('attendees')
        ).filter(
            attendee_count__gt=F('max_capacity')
        )
 
 
 
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
 
    def __str__(self):
        return self.name
 
 
class Event(models.Model):
    objects = EventManager()
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='events'
    )
    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='organized_events'
    )
    attendees = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name='registered_events'
    )
    price = models.DecimalField(max_digits=8, decimal_places=2)
    max_capacity = models.PositiveIntegerField()
    date = models.DateTimeField()
    is_active = models.BooleanField(default=True)
 
    def __str__(self):
        return self.title
 