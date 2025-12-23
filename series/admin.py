from django.contrib import admin
from .models import Season, Episode

class EpisodeInline(admin.StackedInline):
    model = Episode
    extra = 1

@admin.register(Season)
class SeasonAdmin(admin.ModelAdmin):
    inlines = [EpisodeInline]
    list_display = ('title', 'number')

@admin.register(Episode)
class EpisodeAdmin(admin.ModelAdmin):
    list_display = ('title', 'season', 'number')
    list_filter = ('season',)