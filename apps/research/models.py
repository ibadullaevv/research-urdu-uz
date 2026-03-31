from django.db import models


class ResearchDirection(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nomi")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    description = models.TextField(verbose_name="Tavsif")
    icon = models.CharField(max_length=50, blank=True, verbose_name="Ikonka (CSS class)")
    image = models.ImageField(upload_to='research/', blank=True, null=True, verbose_name="Rasm")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        ordering = ['order']
        verbose_name = "Tadqiqot yo'nalishi"
        verbose_name_plural = "Tadqiqot yo'nalishlari"

    def __str__(self):
        return self.name
