from django.db import models


class Banner(models.Model):
    title = models.CharField(max_length=255, verbose_name="Sarlavha")
    subtitle = models.CharField(max_length=500, blank=True, verbose_name="Qo'shimcha matn")
    image = models.ImageField(upload_to='banners/', verbose_name="Rasm")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        ordering = ['order']
        verbose_name = "Banner"
        verbose_name_plural = "Bannerlar"

    def __str__(self):
        return self.title


class AboutCenter(models.Model):
    title = models.CharField(max_length=255, verbose_name="Sarlavha")
    description = models.TextField(verbose_name="Tavsif")
    image = models.ImageField(upload_to='about/', blank=True, null=True, verbose_name="Rasm")

    class Meta:
        verbose_name = "Markaz haqida"
        verbose_name_plural = "Markaz haqida"

    def __str__(self):
        return self.title


class ContactInfo(models.Model):
    address = models.TextField(verbose_name="Manzil")
    phone = models.CharField(max_length=50, verbose_name="Telefon")
    email = models.EmailField(verbose_name="Email")
    map_embed = models.TextField(blank=True, verbose_name="Xarita (iframe)")
    working_hours = models.CharField(max_length=255, blank=True, verbose_name="Ish vaqti")

    class Meta:
        verbose_name = "Aloqa ma'lumoti"
        verbose_name_plural = "Aloqa ma'lumotlari"

    def __str__(self):
        return self.email


class ContactMessage(models.Model):
    name = models.CharField(max_length=255, verbose_name="Ism")
    email = models.EmailField(verbose_name="Email")
    subject = models.CharField(max_length=255, verbose_name="Mavzu")
    message = models.TextField(verbose_name="Xabar")
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False, verbose_name="O'qilgan")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Xabar"
        verbose_name_plural = "Xabarlar"

    def __str__(self):
        return f"{self.name} - {self.subject}"
