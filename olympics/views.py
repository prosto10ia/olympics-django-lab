from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Count, Avg
from .models import NOCRegion, Game, Sport, Event, Athlete, Participation
from .forms import EventForm

def home(request):
    medal_filter = Participation.objects.filter(medal__in=['Gold', 'Silver', 'Bronze'])

    context = {
        'noc_regions': list(NOCRegion.objects.values('noc', 'region')[:20]),
        'games': list(Game.objects.values('games', 'year', 'season', 'city')[:20]),
        'sports': list(Sport.objects.values('sport')[:20]),
        'events': list(Event.objects.values('event', 'sport__sport')[:20]),
        'athletes': list(Athlete.objects.values('athlete_id', 'name', 'sex')[:20]),
        'participations': list(Participation.objects.values(
            'athlete__name', 'game__games', 'event__event', 'noc__noc', 'team', 'age', 'height', 'weight', 'medal')[:20]),
        'total_medals': medal_filter.count(),
        'medals_by_noc': list(medal_filter
            .values('noc__region')
            .annotate(count=Count('id'))
            .order_by('-count')[:10]),
        'avg_age': Participation.objects.aggregate(avg=Avg('age'))['avg'],
        'medals_by_sport': list(medal_filter
            .values('event__sport__sport')
            .annotate(count=Count('id'))
            .order_by('-count')[:10]),
    }
    return render(request, 'home.j2', context, using='jinja2')



def event_list(request):
    events_qs = Event.objects.all().order_by('event')
    paginator = Paginator(events_qs, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'event_list.j2', {
        'events': page_obj,
        'page_obj': page_obj,
        'paginator': paginator,
        'is_paginated': page_obj.has_other_pages(),
    }, using='jinja2')


def event_add(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('event_list')
    else:
        form = EventForm()
    return render(request, 'event_form.j2', {'form': form}, using='jinja2')


def event_edit(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('event_list')
    else:
        form = EventForm(instance=event)
    return render(request, 'event_form.j2', {'form': form, 'object': event}, using='jinja2')


def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        event.delete()
        return redirect('event_list')
    return render(request, 'event_confirm_delete.j2', {'object': event}, using='jinja2')