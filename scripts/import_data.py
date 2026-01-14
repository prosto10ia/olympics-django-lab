import pandas as pd
import os
import django
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lab2.settings')
django.setup()

from olympics.models import NOCRegion, Game, Sport, Event, Athlete, Participation

# Правильные пути к CSV — data на одном уровне с scripts
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATHLETE_CSV = os.path.join(BASE_DIR, 'data', 'athlete_events.csv')
NOC_CSV = os.path.join(BASE_DIR, 'data', 'noc_regions.csv')

print("Начинаем импорт данных...")

# NOC Regions
print("1/6: Загрузка NOC regions...")
noc_df = pd.read_csv(NOC_CSV)
for _, row in noc_df.iterrows():
    NOCRegion.objects.get_or_create(
        noc=row['NOC'],
        defaults={'region': row['region'], 'notes': row.get('notes')}
    )

# Основной датасет
print("2/6: Загрузка athlete_events...")
athlete_df = pd.read_csv(ATHLETE_CSV)

# Games
print("3/6: Создание Games...")
unique_games = athlete_df[['Games', 'Year', 'Season', 'City']].drop_duplicates()
for _, row in unique_games.iterrows():
    Game.objects.get_or_create(
        games=row['Games'],
        defaults={'year': row['Year'], 'season': row['Season'], 'city': row['City']}
    )

# Sports
print("4/6: Создание Sports...")
for sport in athlete_df['Sport'].unique():
    Sport.objects.get_or_create(sport=sport)

# Events
print("5/6: Создание Events...")
unique_events = athlete_df[['Sport', 'Event']].drop_duplicates()
for _, row in unique_events.iterrows():
    sport_obj = Sport.objects.get(sport=row['Sport'])
    Event.objects.get_or_create(event=row['Event'], sport=sport_obj)

# Athletes
print("6/6: Создание Athletes...")
unique_athletes = athlete_df[['ID', 'Name', 'Sex']].drop_duplicates()
for _, row in unique_athletes.iterrows():
    Athlete.objects.get_or_create(
        athlete_id=row['ID'],
        defaults={'name': row['Name'], 'sex': row['Sex']}
    )

# Participations — самая долгая часть
print("Создание Participations (это займёт 10–15 минут, не прерывай)...")
count = 0
for chunk in pd.read_csv(ATHLETE_CSV, chunksize=10000):
    for _, row in chunk.iterrows():
        try:
            athlete = Athlete.objects.get(athlete_id=row['ID'])
            game = Game.objects.get(games=row['Games'])
            sport = Sport.objects.get(sport=row['Sport'])
            event = Event.objects.get(event=row['Event'], sport=sport)
            noc = NOCRegion.objects.get(noc=row['NOC'])

            medal = row['Medal'] if pd.notna(row['Medal']) else None
            age = int(row['Age']) if pd.notna(row['Age']) else None
            height = int(row['Height']) if pd.notna(row['Height']) else None
            weight = int(row['Weight']) if pd.notna(row['Weight']) else None

            Participation.objects.get_or_create(
                athlete=athlete,
                game=game,
                event=event,
                noc=noc,
                defaults={
                    'team': row['Team'],
                    'age': age,
                    'height': height,
                    'weight': weight,
                    'medal': medal,
                }
            )
            count += 1
            if count % 5000 == 0:
                print(f"Обработано {count} участий...")
        except Exception as e:
            print(f"Ошибка в строке {row.get('ID', 'unknown')}: {e}")

print(f"Импорт завершён! Загружено ~{count} записей об участиях.")
print("Теперь запускай: python manage.py runserver")