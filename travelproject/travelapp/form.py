from django.forms.models import ModelForm

from .models import *


class destinationform(ModelForm):
    class Meta:
        model=destinationtable
        fields=['name','address','description','latitude','longitude','image']

class eventform(ModelForm):
    class Meta:
        model=eventtable
        fields=['season']

class hotelform(ModelForm):
    class Meta:
        model=hoteltable
        fields=['name','latitude','longitude','fileimages','rating']

class reviewform(ModelForm):
    class Meta:
        model=reviewtable
        fields=['review','destination']

class tourismform(ModelForm):
    class Meta:
        model=tourismtable
        fields=['Name','image','detail','rating','budget']
