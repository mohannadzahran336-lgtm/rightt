from django.db import models


class CompanyInfo(models.Model):
    name = models.CharField(max_length=200, default='Right Tec')
    location = models.CharField(max_length=200, default='SANA\'A, Yemen')
    license_number = models.CharField(max_length=50, default='16/2010')
    ceo_name = models.CharField(max_length=200, default='BME. Esmail Almahdi')
    phone = models.CharField(max_length=20, default='00967 770 770 470')
    whatsapp = models.CharField(max_length=20, default='00967 775 012 345')
    email = models.EmailField(default='info@right-tec-medical.com')
    email_secondary = models.EmailField(default='eng.almahdi@gmail.com')
    website = models.URLField(default='www.right-tec-medical.com')
    mission = models.TextField(default='To provide high-quality medical products and services')
    vision = models.TextField(default='To be the leading medical solutions provider')
    logo = models.ImageField(upload_to='company/', null=True, blank=True)
    
    class Meta:
        verbose_name = 'Company Information'
        verbose_name_plural = 'Company Information'
    
    def __str__(self):
        return self.name


class Feature(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, help_text='Font Awesome icon class')
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title
