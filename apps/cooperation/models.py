from django.db import models


class Partner(models.Model):
    TYPE_CHOICES = [
        ('university', "Xorijiy universitet"),
        ('institute', "Ilmiy institut"),
        ('industry', "Sanoat hamkori"),
    ]

    name = models.CharField(max_length=255, verbose_name="Nomi")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    partner_type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Turi")
    country = models.CharField(max_length=100, blank=True, verbose_name="Davlat")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    website = models.URLField(blank=True, verbose_name="Veb-sayt")
    logo = models.ImageField(upload_to='partners/', blank=True, null=True, verbose_name="Logotip")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        ordering = ['name']
        verbose_name = "Hamkor"
        verbose_name_plural = "Hamkorlar"

    def __str__(self):
        return self.name


class Memorandum(models.Model):
    partner = models.ForeignKey(
        Partner, on_delete=models.CASCADE,
        related_name='memorandums', verbose_name="Hamkor"
    )
    title = models.CharField(max_length=500, verbose_name="Nomi")
    signed_date = models.DateField(verbose_name="Imzolangan sana")
    file = models.FileField(upload_to='memorandums/', blank=True, verbose_name="Fayl (PDF)")
    description = models.TextField(blank=True, verbose_name="Tavsif")

    class Meta:
        ordering = ['-signed_date']
        verbose_name = "Memorandum"
        verbose_name_plural = "Memorandumlar"

    def __str__(self):
        return self.title
