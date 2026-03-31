from django.db import models


class News(models.Model):
    CATEGORY_CHOICES = [
        ('seminar', "Seminar"),
        ('conference', "Konferensiya"),
        ('grant', "Grant yutuqlari"),
        ('defense', "Himoya"),
        ('other', "Boshqa"),
    ]

    title = models.CharField(max_length=500, verbose_name="Sarlavha")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other', verbose_name="Kategoriya")
    content = models.TextField(verbose_name="Matn")
    image = models.ImageField(upload_to='news/', blank=True, null=True, verbose_name="Rasm")
    published_date = models.DateTimeField(verbose_name="Nashr sanasi")
    is_published = models.BooleanField(default=True, verbose_name="Nashr qilingan")
    views = models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar")

    class Meta:
        ordering = ['-published_date']
        verbose_name = "Yangilik"
        verbose_name_plural = "Yangiliklar"

    def __str__(self):
        return self.title
