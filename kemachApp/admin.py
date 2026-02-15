from django.contrib import admin
from django.utils.html import format_html
from nested_admin import NestedModelAdmin, NestedTabularInline, NestedStackedInline
# Register your models here.

from . import models

class MachinerySpecificationColumnInline(NestedTabularInline):
    model = models.MachinerySpecificationColumn
    extra = 1

class MachinerySpecificationRowInline(NestedStackedInline):
    model = models.MachinerySpecificationRow
    extra = 1
    inlines = [MachinerySpecificationColumnInline]

class MachineryAdmin(NestedModelAdmin):
    search_fields = ('id','name', 'category', 'rock_category','sub_category')
    list_display = ('id','name', 'category', 'rock_category','sub_category' ,'image_preview','image2_preview', 'image3_preview', 'image4_preview')
    inlines = [MachinerySpecificationRowInline]
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="200" height="100" style="object-fit: cover;"/>', obj.image.url)
        return "No Image"
    image_preview.short_description = 'Image Preview'

    def image2_preview(self, obj):
        if obj.image2:
            return format_html('<img src="{}" width="200" height="100" style="object-fit: cover;"/>', obj.image2.url)
        return "No Image"
    image2_preview.short_description = 'Image2 Preview'

    def image3_preview(self, obj):
        if obj.image3:
            return format_html('<img src="{}" width="200" height="100" style="object-fit: cover;"/>', obj.image3.url)
        return "No Image"
    image3_preview.short_description = 'Image3 Preview'

    def image4_preview(self, obj):
        if obj.image4:
            return format_html('<img src="{}" width="200" height="100" style="object-fit: cover;"/>', obj.image4.url)
        return "No Image"
    image4_preview.short_description = 'Image4 Preview'

admin.site.register(models.Machinery, MachineryAdmin)

class AttachmentsAdmin(admin.ModelAdmin):
    search_fields = ('name', 'category')
    list_display = ('name', 'category', 'image_preview')

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="200" height="100" style="object-fit: cover;"/>', obj.image.url)
        return "No Image"
    image_preview.short_description = 'Image Preview'

admin.site.register(models.Attachments, AttachmentsAdmin)

class PartsAdmin(admin.ModelAdmin):
    search_fields = ('name', 'category')
    list_display = ('name', 'category', 'image_preview')

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="200" height="100" style="object-fit: cover;"/>', obj.image.url)
        return "No Image"
    image_preview.short_description = 'Image Preview'

admin.site.register(models.Parts, PartsAdmin)

admin.site.register(models.Service)
admin.site.register(models.HomeSlider)
admin.site.register(models.NearestShowroom)
admin.site.register(models.TestDrive)
admin.site.register(models.Comment)
admin.site.register(models.Contact)



class SpecItemsInline(NestedTabularInline):
    model = models.SpecColumns
    extra = 3


class ProductSprcInline(NestedStackedInline):
    model = models.ProductSpecRow
    extra = 1
    inlines = [SpecItemsInline]


class ProductSampleAdmin(NestedModelAdmin):
    inlines = [ProductSprcInline]


admin.site.register(models.ProductSample, ProductSampleAdmin)