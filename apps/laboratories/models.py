from django.db import models


class Laboratory(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nomi")
    slug = models.SlugField(unique=True, verbose_name="Slug")
    description = models.TextField(verbose_name="Laboratoriya haqida")
    directions = models.ManyToManyField(
        'research.ResearchDirection', blank=True,
        related_name='laboratories', verbose_name="Ilmiy yo'nalishlar"
    )
    center = models.ForeignKey(
        'centers.Center', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='laboratories', verbose_name="Markaz"
    )
    image = models.ImageField(upload_to='laboratories/images/', blank=True, null=True, verbose_name="Rasm")
    logo = models.ImageField(upload_to='laboratories/logos/', blank=True, null=True, verbose_name="Logotip")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        ordering = ['order']
        verbose_name = "Laboratoriya"
        verbose_name_plural = "Laboratoriyalar"

    def __str__(self):
        return self.name


class Equipment(models.Model):
    laboratory = models.ForeignKey(
        Laboratory, on_delete=models.CASCADE,
        related_name='equipment', verbose_name="Laboratoriya"
    )
    name = models.CharField(max_length=255, verbose_name="Nomi")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    image = models.ImageField(upload_to='equipment/', blank=True, null=True, verbose_name="Rasm")

    class Meta:
        verbose_name = "Asbob-uskuna"
        verbose_name_plural = "Asbob-uskunalar"

    def __str__(self):
        return self.name


class Staff(models.Model):
    laboratory = models.ForeignKey(
        Laboratory, on_delete=models.CASCADE,
        related_name='staff', verbose_name="Laboratoriya"
    )
    full_name = models.CharField(max_length=255, verbose_name="F.I.O.")
    position = models.CharField(max_length=255, verbose_name="Lavozimi")
    degree = models.CharField(max_length=255, blank=True, verbose_name="Ilmiy daraja")
    email = models.EmailField(blank=True, verbose_name="Email")
    phone = models.CharField(max_length=50, blank=True, verbose_name="Telefon")
    photo = models.ImageField(upload_to='staff/', blank=True, null=True, verbose_name="Rasm")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        ordering = ['order']
        verbose_name = "Xodim"
        verbose_name_plural = "Xodimlar"

    def __str__(self):
        return self.full_name
