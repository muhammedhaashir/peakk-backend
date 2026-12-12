from rest_framework import serializers

from travelapp.models import *


class logintableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=logintable
        fields=['username','password','type']

class destinationtableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=destinationtable
        fields=['name','address','description','latitude','longitude','image']

class attractiontableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=attractiontable
        fields=['DESTINATIONID','atractionname','image','description']

class hoteltableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=hoteltable
        fields=['DESTINATIONID','name','latitude','longitude','fileimages','rating','budget']

class tourismtableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=tourismtable
        fields=['name','images','detail','rating','budget']

class usertableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=usertable
        fields=['loginid','name','gender','address','email','contact']

class bookingtableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=bookingtable
        fields=['DESTINATION','USER','date','numberofperson','status','paymentmethod','payment','amount']

class reviewtableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=reviewtable
        fields=['USER','review','destination']

class eventtableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=eventtable
        fields=['DESTINATION','name']

class packagetableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=packagetable
        fields=['DESTINATION','name','description','duration','amount']

class offertableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=offertable
        fields=['DESTINATION','packagetable','date','amount']

class preferencetableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=preferencetable
        fields=['destination','intrest','amount']

class historytableserilalsers(serializers.ModelSerializer):
    class Meta:
        model=historytable
        fields=['DESTINATION','USER','date']