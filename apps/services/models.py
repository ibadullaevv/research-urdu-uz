from django.db import models


class Service(models.Model):
    title = models.CharField(max_length=255, verbose_name="Nomi")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    description = models.TextField(verbose_name="Tavsif")
    laboratory = models.ForeignKey(
        'laboratories.Laboratory', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='services', verbose_name="Laboratoriya"
    )
    price = models.CharField(max_length=255, blank=True, verbose_name="Narxi")
    image = models.ImageField(upload_to='services/', blank=True, null=True, verbose_name="Rasm")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        ordering = ['order']
        verbose_name = "Xizmat"
        verbose_name_plural = "Xizmatlar"

    def __str__(self):
        return self.title
