from django.shortcuts import render, get_object_or_404
from .models import Season, Episode

# Новая главная: только постеры сезонов
def main_page(request):
    seasons = Season.objects.all()
    return render(request, 'series/main.html', {'seasons': seasons})

# Страница конкретного сезона (список серий)
def season_detail(request, season_id):
    season = get_object_or_404(Season, id=season_id)
    episodes = season.episodes.all()
    all_seasons = Season.objects.all()
    return render(request, 'series/season_detail.html', {
        'season': season,
        'episodes': episodes,
        'all_seasons': all_seasons
    })

# Страница просмотра серии
def episode_detail(request, episode_id):
    episode = get_object_or_404(Episode, id=episode_id)
    
    # Логика переключения серий
    next_episode = Episode.objects.filter(season=episode.season, number__gt=episode.number).first()
    prev_episode = Episode.objects.filter(season=episode.season, number__lt=episode.number).last()
    
    # Все сезоны и серии для бокового меню
    all_seasons = Season.objects.prefetch_related('episodes').all()
    
    return render(request, 'series/episode.html', {
        'episode': episode,
        'next_episode': next_episode,
        'prev_episode': prev_episode,
        'all_seasons': all_seasons
    })