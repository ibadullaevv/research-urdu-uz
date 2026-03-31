from django.db import models


class Project(models.Model):
    TYPE_CHOICES = [
        ('state', "Davlat granti"),
        ('international', "Xalqaro grant"),
        ('internal', "Universitet ichki loyihasi"),
    ]
    STATUS_CHOICES = [
        ('active', "Amalga oshirilmoqda"),
        ('completed', "Yakunlangan"),
        ('planned', "Rejalashtirilgan"),
    ]

    title = models.CharField(max_length=500, verbose_name="Nomi")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    project_type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Turi")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name="Holati")
    description = models.TextField(verbose_name="Tavsif")
    laboratory = models.ForeignKey(
        'laboratories.Laboratory', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='projects', verbose_name="Laboratoriya"
    )
    direction = models.ForeignKey(
        'research.ResearchDirection', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='projects', verbose_name="Yo'nalish"
    )
    start_year = models.PositiveIntegerField(verbose_name="Boshlanish yili")
    end_year = models.PositiveIntegerField(blank=True, null=True, verbose_name="Tugash yili")
    budget = models.CharField(max_length=255, blank=True, verbose_name="Byudjet")
    leader = models.CharField(max_length=255, blank=True, verbose_name="Rahbar")
    image = models.ImageField(upload_to='projects/', blank=True, null=True, verbose_name="Rasm")

    class Meta:
        ordering = ['-start_year']
        verbose_name = "Ilmiy loyiha"
        verbose_name_plural = "Ilmiy loyihalar"

    def __str__(self):
        return self.title
