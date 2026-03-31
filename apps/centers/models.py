from django.db import models


class Center(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nomi")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    founded_year = models.PositiveIntegerField(verbose_name="Tashkil topgan yili")
    mission = models.TextField(verbose_name="Missiya va strategiya")
    goals = models.TextField(verbose_name="Maqsad va vazifalar")
    structure = models.TextField(blank=True, verbose_name="Tashkiliy tuzilma")
    development_plan = models.TextField(blank=True, verbose_name="Rivojlanish rejasi")
    charter_pdf = models.FileField(upload_to='centers/charters/', blank=True, verbose_name="Nizom (PDF)")
    logo = models.ImageField(upload_to='centers/logos/', blank=True, null=True, verbose_name="Logotip")
    image = models.ImageField(upload_to='centers/images/', blank=True, null=True, verbose_name="Rasm")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        ordering = ['order']
        verbose_name = "Ilmiy-innovatsion markaz"
        verbose_name_plural = "Ilmiy-innovatsion markazlar"

    def __str__(self):
        return self.name
