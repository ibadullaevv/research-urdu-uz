from django.db import models


class Result(models.Model):
    TYPE_CHOICES = [
        ('scopus', "SCOPUS maqola"),
        ('wos', "Web of Science"),
        ('patent', "Patent"),
        ('monograph', "Monografiya"),
        ('dissertation', "Dissertatsiya"),
    ]

    title = models.CharField(max_length=500, verbose_name="Nomi")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    result_type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Turi")
    authors = models.CharField(max_length=500, verbose_name="Mualliflar")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    laboratory = models.ForeignKey(
        'laboratories.Laboratory', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='results', verbose_name="Laboratoriya"
    )
    year = models.PositiveIntegerField(verbose_name="Yil")
    journal = models.CharField(max_length=500, blank=True, verbose_name="Jurnal/Nashr")
    doi_link = models.URLField(blank=True, verbose_name="DOI/Havola")
    file = models.FileField(upload_to='results/', blank=True, verbose_name="Fayl (PDF)")

    class Meta:
        ordering = ['-year']
        verbose_name = "Ilmiy natija"
        verbose_name_plural = "Ilmiy natijalar"

    def __str__(self):
        return self.title
