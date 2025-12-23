from django.db import models

class Season(models.Model):
    number = models.PositiveIntegerField("Номер сезона")
    title = models.CharField("Название", max_length=100, default="Сезон")
    description = models.TextField("Описание сезона", blank=True)
    poster = models.ImageField("Постер", upload_to='seasons/')
    
    class Meta:
        verbose_name = "Сезон"
        verbose_name_plural = "Сезоны"
        ordering = ['number']

    def __str__(self):
        return f"Сезон {self.number}"

class Episode(models.Model):
    season = models.ForeignKey(Season, on_delete=models.CASCADE, related_name='episodes', verbose_name="Сезон")
    number = models.PositiveIntegerField("Номер серии")
    title = models.CharField("Название серии", max_length=200)
    description = models.TextField("Описание серии")
    thumbnail = models.ImageField("Картинка серии", upload_to='episodes/')
    # Добавили поле для ссылки на видео
    video_url = models.URLField("Ссылка на видео (Embed)", blank=True, null=True, help_text="Вставь сюда ссылку для встраивания (например, с YouTube: https://www.youtube.com/embed/код)")
    
    class Meta:
        verbose_name = "Эпизод"
        verbose_name_plural = "Эпизоды"
        ordering = ['season', 'number']

    def __str__(self):
        return f"S{self.season.number}E{self.number} - {self.title}"