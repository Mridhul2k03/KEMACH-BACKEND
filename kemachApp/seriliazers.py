from rest_framework import serializers
from .models import *
import re
from bs4 import BeautifulSoup

def clean_html_remove_styles(html):
    soup = BeautifulSoup(html, "lxml")

    # Remove style attributes from all tags
    for tag in soup.find_all(True):
        tag.attrs.pop("style", None)

    # OPTIONAL: remove html/body tags
    if soup.body:
        return soup.body.decode_contents()

    return str(soup)

class MachinerySpecificationColumnSerializer(serializers.ModelSerializer):
    class Meta:
        model = MachinerySpecificationColumn
        fields = ['value']
    
    def to_representation(self, instance):
        return instance.value
class MachinerySpecificationRowSerializer(serializers.ModelSerializer):
    machineryspecificationcolumn = MachinerySpecificationColumnSerializer(many=True, read_only=True)
    class Meta:
        model = MachinerySpecificationRow
        fields = ["machineryspecificationcolumn"]


class MachinerySerializer(serializers.ModelSerializer):
    overview = serializers.SerializerMethodField()
    machineryspecificationrow = MachinerySpecificationRowSerializer(many=True, read_only=True)
    class Meta:
        model = Machinery
        fields = '__all__'

    def get_overview(self, obj):
        if not obj.overview:
            return ""
        return clean_html_remove_styles(obj.overview)
    
    def to_representation(self, instance):  
        data = super().to_representation(instance)
        data['overview'] = clean_html_remove_styles(data['overview'])
        data["overview"] = data["overview"].replace("\r\n", "")
        data["overview"] = data["overview"].replace("\r", "")
        data["overview"] = data["overview"].replace("\n", "")
        return data
        
class AttachmentsSerializer(serializers.ModelSerializer):
    machinery = MachinerySerializer(read_only = True)
    class Meta:
        model = Attachments
        fields = "__all__"
        
class NearestShowroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = NearestShowroom
        fields = "__all__"

class TestDriveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestDrive
        fields = "__all__"

class ServiceSerializer(serializers.ModelSerializer):
    class Meta: 
        model = Service 
        fields = "__all__"        

class SliderSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeSlider
        fields = "__all__"
        
class PartsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Parts
        fields = "__all__"
        
class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = "__all__"

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = "__all__"


class SpecColumnsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpecColumns
        fields = ['item']

    def to_representation(self, instance):
        return instance.item

class ProductSpecRowSerializer(serializers.ModelSerializer):
    spec_columns = SpecColumnsSerializer(many=True,read_only=True)
    class Meta:
        model = ProductSpecRow
        fields = ['spec_columns']
    

class ProductSampleSerializer(serializers.ModelSerializer):
    spec_rows = ProductSpecRowSerializer(many=True,read_only=True)
    description = serializers.SerializerMethodField()
    class Meta:
        model = ProductSample
        fields = "__all__"
    
    def get_description(self, obj):
        if not obj.description:
            return ""
        return clean_html_remove_styles(obj.description)
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['description'] = clean_html_remove_styles(data['description'])
        data["description"] = data["description"].replace("\r\n", "")
        data["description"] = data["description"].replace("\r", "")
        data["description"] = data["description"].replace("\n", "")
        return data