import django_filters
from.models import Perfume

class PerfumeFilter(django_filters.FilterSet):
    class Meta:
        model = Perfume
        fields = {
            'brand': ['exact'],
            'price': ['lte',  'gte'],
            'volume': ['exact'],
            'has_stock': ['exact']
        }

        