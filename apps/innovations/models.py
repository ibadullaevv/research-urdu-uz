from django.db import models


class Innovation(models.Model):
    TYPE_CHOICES = [
        ('patent', "Patentlangan ishlanma"),
        ('industry', "Sanoat hamkorligi natijasi"),
        ('commercial', "Tijoratlashtirilgan ishlanma"),
        ('prototype', "Tajriba namunasi"),
    ]

    title = models.CharField(max_length=500, verbose_name="Nomi")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    innovation_type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Turi")
    description = models.TextField(verbose_name="Tavsif")
    image = models.ImageField(upload_to='innovations/', blank=True, null=True, verbose_name="Rasm")
    year = models.PositiveIntegerField(verbose_name="Yil")
    laboratory = models.ForeignKey(
        'laboratories.Laboratory', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='innovations', verbose_name="Laboratoriya"
    )

    class Meta:
        ordering = ['-year']
        verbose_name = "Innovatsion ishlanma"
        verbose_name_plural = "Innovatsion ishlanmalar"

    def __str__(self):
        return self.title
