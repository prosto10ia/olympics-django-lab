from django.db import models

class NOCRegion(models.Model):
    noc = models.CharField(max_length=3, primary_key=True)
    region = models.CharField(max_length=100)
    notes = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.region

class Game(models.Model):
    games = models.CharField(max_length=50, primary_key=True)
    year = models.IntegerField()
    season = models.CharField(max_length=10)
    city = models.CharField(max_length=50)

    def __str__(self):
        return self.games

class Sport(models.Model):
    sport = models.CharField(max_length=100, primary_key=True)

    def __str__(self):
        return self.sport

class Event(models.Model):
    event = models.CharField(max_length=200)
    sport = models.ForeignKey(Sport, on_delete=models.CASCADE)

    def __str__(self):
        return self.event

class Athlete(models.Model):
    athlete_id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=200)
    sex = models.CharField(max_length=1)

    def __str__(self):
        return self.name

class Participation(models.Model):
    athlete = models.ForeignKey(Athlete, on_delete=models.CASCADE)
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    noc = models.ForeignKey(NOCRegion, on_delete=models.CASCADE)
    team = models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    height = models.IntegerField(null=True, blank=True)
    weight = models.IntegerField(null=True, blank=True)
    medal = models.CharField(max_length=10, null=True, blank=True)