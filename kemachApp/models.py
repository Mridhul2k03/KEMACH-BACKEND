from django.db import models
from django.contrib.auth.models import User
from django.forms import ValidationError
from django.utils import timezone
import datetime
from tinymce.models import HTMLField
from ckeditor.fields import RichTextField

class Machinery(models.Model):
    BRAND_CHOICES = (
        ('BOBCAT','BOBCAT'),
        ('GAINWELL','GAINWELL'),
        ('INDO_FARM_CRANES','INDO_FARM_CRANES'),
    )
    CATEGORY_CHOICES = (
        ('Skid_Steer_Loaders','Skid_Steer_Loaders'),
        ('Mini_Excavators','Mini_Excavators'),
        ('Backhoe_Loaders','Backhoe_Loaders'),
        ('Rock_Breakers','Rock_Breakers'),
        ('Hydraulic_Attachments_and_Drill_Bits','Hydraulic_Attachments_and_Drill_Bits'),
        ('Electric_Compressors','Electric_Compressors'),
        ('Asphalt','Asphalt'),
        ('Concrete','Concrete'),
        ('Indo_Farm_Cranes','Indo_Farm_Cranes')
    )
    SUB_CATEGORY = (
        ('hydraulic_Attachments','hydraulic_Attachments'),
        ('drill_Bits','drill_Bits'),
        ('INDO_POWER_FN_SERIES(4WD)','INDO_POWER_FN_SERIES(4WD)'),
        ('INDO_POWER_FNX_SERIES(2WD)','INDO_POWER_FNX_SERIES(2WD)'),
        ('INDO_POWER_CONVENTIONAL_PICK_N_CARRY_CRANES','INDO_POWER_CONVENTIONAL_PICK_N_CARRY_CRANES'),
        )
    ROCK_SERIES = (
        ('none','none'),
        ('SAGA','SAGA'),
        ('MS','MS'),
        ('RB','RB')
    )
    brand = models.CharField(max_length=255, choices=BRAND_CHOICES,default='BOBCAT')
    category = models.CharField(max_length=255, choices=CATEGORY_CHOICES)
    sub_category = models.CharField(max_length=255, choices=SUB_CATEGORY , null=True,blank=True)
    rock_category = models.CharField(max_length=255, choices=ROCK_SERIES , null=True,blank=True)
    name = models.CharField(max_length=255)
    image = models.ImageField(upload_to='machinery')
    image2 = models.ImageField(upload_to='machinery',null=True,blank=True)
    image3 = models.ImageField(upload_to='machinery',null=True,blank=True)
    image4 = models.ImageField(upload_to='machinery',null=True,blank=True)
    sub_description = models.TextField(null=True,blank=True)
    description = models.TextField()
    power = models.CharField(max_length=255 ,null=True,blank=True)
    weight = models.CharField(max_length=255 ,null=True,blank=True)
    iso  = models.CharField(max_length=255 ,null=True,blank=True)
    capacity = models.CharField(max_length=255 ,null=True,blank=True)
    batch_cycle_time= models.CharField(max_length=255 ,null=True,blank=True)
    number_of_bins = models.CharField(max_length=255 ,null=True,blank=True)
    bin_capacity = models.CharField(max_length=255 ,null=True,blank=True)
    aggregate_bin_type = models.CharField(max_length=255 ,null=True,blank=True)
    plant_capacity = models.CharField(max_length=255 ,null=True,blank=True)
    available = models.BooleanField(default=True)
    available_for_test_drive = models.BooleanField(default=True)
    brochure = models.FileField(upload_to='machinery_brochure',null=True,blank=True)
    overview = HTMLField(null=True,blank=True)

    def __str__(self):
        return self.name

class MachinerySpecificationRow(models.Model):
    machinery = models.ForeignKey(Machinery, on_delete=models.CASCADE, related_name='machineryspecificationrow')

    def __str__(self):
        return self.machinery.name

class MachinerySpecificationColumn(models.Model):
    machineryspecificationrow = models.ForeignKey(MachinerySpecificationRow, on_delete=models.CASCADE, related_name='machineryspecificationcolumn')
    value = models.CharField(max_length=255)

    def __str__(self):
        return self.machineryspecificationrow.machinery.name


class NearestShowroom(models.Model):
    name = models.CharField(max_length=255)
    place = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    pincode = models.CharField(max_length=255)
    location_link = models.CharField(max_length=1055)
    image = models.ImageField(upload_to='nearest_showroom',null=True,blank=True)
    
class Attachments(models.Model):
    CATEGORY_CHOICES = (
        ('Skid_Steer_Loaders','Skid_Steer_Loaders'),
        ('Mini_Excavators','Mini_Excavators'),
        ('Backhoe_Loaders','Backhoe_Loaders'),
        ('Rock_Breakers','Rock_Breakers'),
        ('Hydraulic_Attachments_and_Drill_Bits','Hydraulic_Attachments_and_Drill_Bits'),
        ('Electric_Compressors','Electric_Compressors'),
        ('Asphalt','Asphalt'),
        ('Concrete','Concrete')
    )
    category = models.CharField(max_length=255, choices=CATEGORY_CHOICES,null=True,blank=True)
    # machinery = models.ForeignKey(Machinery, on_delete=models.CASCADE,null=True,blank=True)
    image = models.ImageField(upload_to='attachments')
    name = models.CharField(max_length=255)
    description = models.CharField(max_length=255,null=True,blank=True)

    def __str__(self):
        return f'{self.name} - {self.category}'

class TestDrive(models.Model):
    name= models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    phone = models.CharField(max_length=255)
    machinery = models.CharField(max_length=255)
    nearestshowroom = models.CharField(max_length=655)
    booked_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name + self.machinery + self.nearestshowroom

class Service(models.Model):
    name= models.CharField(max_length=255)
    phone = models.CharField(max_length=255)
    machinery = models.CharField(max_length=255)
    service_type = models.CharField(max_length=255)
    nearestshowroom = models.CharField(max_length=255)
    register = models.CharField(max_length=255)
    interested_date = models.DateField()
    interested_time = models.TimeField()
    booked_at = models.DateTimeField(auto_now_add=True)
    
    def clean(self):
        super().clean()

        # Define the allowed booking times
        start_time = datetime.time(9, 0, 0)  # 9:00 AM
        end_time = datetime.time(21, 0, 0)   # 9:00 PM

        # Validate that the intrusted_time is within the allowed time range
        if not (start_time <= self.intrusted_time <= end_time):
            raise ValidationError("Booking time must be between 9:00 AM and 9:00 PM.")
    
    def __str__(self):
        return self.name + self.machinery

class Comment(models.Model):
    image = models.ImageField(upload_to='comments',blank=True, null=True)
    name = models.CharField(max_length=255,blank=True, null=True)
    email = models.EmailField(max_length=255,blank=True, null=True)
    comment = models.TextField()

class HomeSlider(models.Model):
    image = models.ImageField(upload_to='home_slider')
    caption = models.CharField(max_length=255, blank=True, null=True)

class Parts(models.Model):
    CATEGORY_CHOICES = (
        ('Skid_Steer_Loaders','Skid_Steer_Loaders'),
        ('Mini_Excavators','Mini_Excavators'),
        ('Backhoe_Loaders','Backhoe_Loaders'),
        ('Rock_Breakers','Rock_Breakers'),
        ('Hydraulic_Attachments_and_Drill_Bits','Hydraulic_Attachments_and_Drill_Bits'),
        ('Electric_Compressors','Electric_Compressors')
    )
    category = models.CharField(max_length=255,choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='attachments')
    name = models.CharField(max_length=255)
    description = models.CharField(max_length=255,null=True,blank=True)
    
class Contact(models.Model):
    equipment = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    streetAddress = models.TextField()
    city = models.CharField(max_length=255)
    zipCode  = models.CharField(max_length=255)
    phone = models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    discussedWithTeam = models.CharField(max_length=255)
    serialNumber = models.CharField(max_length=255)
    preferredContactMethod = models.CharField(max_length=255)
    comments = models.TextField()
    
class ProductSample(models.Model):
    name = models.CharField(max_length=255)
    description = RichTextField()
    
    def __str__(self):
        return self.name

class ProductSpecRow(models.Model):
    product = models.ForeignKey(ProductSample, on_delete=models.CASCADE, related_name='spec_rows')

    def __str__(self):
        return self.product.name

class SpecColumns(models.Model):
    spec = models.ForeignKey(ProductSpecRow, on_delete=models.CASCADE, related_name='spec_columns')
    item = models.CharField(max_length=255)

