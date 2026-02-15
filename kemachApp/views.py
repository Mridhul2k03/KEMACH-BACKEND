from rest_framework import viewsets,generics,views
from rest_framework.permissions import IsAuthenticated
from .models import *
from kemachApp.seriliazers import *
from rest_framework.filters import SearchFilter
from rest_framework.response import Response


class MachineryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Machinery.objects.filter(available_for_test_drive=True)
    serializer_class = MachinerySerializer
    
class AttachmentsViewSet(viewsets.ModelViewSet):
    queryset = Attachments.objects.all()
    serializer_class = AttachmentsSerializer

class NearestShowroomViewSet(viewsets.ModelViewSet):
    queryset = NearestShowroom.objects.all()
    serializer_class = NearestShowroomSerializer

class TestDriveViewSet(viewsets.ModelViewSet):
    queryset = TestDrive.objects.all()
    serializer_class = TestDriveSerializer

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer

class HomeSliderViewset(viewsets.ModelViewSet):
    queryset = HomeSlider.objects.all()
    serializer_class = SliderSerializer

class PartsViewset(viewsets.ModelViewSet):
    queryset = Parts.objects.all()
    serializer_class = PartsSerializer

class MachineSearchView(viewsets.ModelViewSet):
    queryset = Parts.objects.all()
    serializer_class = PartsSerializer


class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    
    
class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    
class SmapleAPIView(views.APIView):
    def get(self,request):
        queryset = ProductSample.objects.all()
        serializer = ProductSampleSerializer(queryset,many=True)
        return Response(serializer.data)