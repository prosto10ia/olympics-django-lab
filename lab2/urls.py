from django.contrib import admin
from django.urls import path

from olympics.views import home, event_list, event_add, event_edit, event_delete

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),

    # CRUD для Event
    path('events/', event_list, name='event_list'),
    path('events/add/', event_add, name='event_add'),
    path('events/<int:pk>/edit/', event_edit, name='event_edit'),
    path('events/<int:pk>/delete/', event_delete, name='event_delete'),
]