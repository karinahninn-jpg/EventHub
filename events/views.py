 
from rest_framework import viewsets, filters
from .models import Category, Event
from .serializers import CategorySerializer, EventSerializer
 
 
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
 
 
class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.select_related(
        'category', 'organizer'
    ).prefetch_related('attendees').all()
 
    serializer_class = EventSerializer
 
    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
 
    search_fields = ['title', 'description', 'category__name']
    ordering_fields = ['price', 'date']
    ordering = ['date']
 