from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_page, name='main_page'), # Главная с постерами
    path('season/<int:season_id>/', views.season_detail, name='season_detail'), # Сезон
    path('episode/<int:episode_id>/', views.episode_detail, name='episode_detail'), # Серия
]