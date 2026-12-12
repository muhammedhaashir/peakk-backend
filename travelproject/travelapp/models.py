from django.db import models

# Create your models here.
class logintable(models.Model):
    username=models.CharField(max_length=200,null=True,blank=True)
    password=models.CharField(max_length=100,null=True,blank=True)
    type=models.CharField(max_length=100,null=True,blank=True)

class destinationtable(models.Model):
    name=models.CharField(max_length=200,null=True,blank=True)
    address=models.CharField(max_length=500,null=True,blank=True)
    description=models.CharField(max_length=300,null=True,blank=True)
    latitude=models.FloatField(max_length=100,null=True,blank=True)
    longitude=models.FloatField(max_length=100,null=True,blank=True)
    image=models.FileField(upload_to='file/',null=True,blank=True)

class attractiontable(models.Model):
    DESTINATIONID=models.ForeignKey(destinationtable,on_delete=models.CASCADE,null=True,blank=True)
    atractionname=models.CharField(max_length=300,null=True,blank=True)
    image=models.FileField(upload_to='atrimage/',null=True,blank=True)
    description=models.CharField(max_length=300,null=True,blank=True)

class hoteltable(models.Model):
    DESTINATION=models.ForeignKey(destinationtable,on_delete=models.CASCADE,null=True,blank=True)
    name=models.CharField(max_length=100,null=True,blank=True)
    latitude=models.FloatField(max_length=100,null=True,blank=True)
    longitude=models.FloatField(max_length=100,null=True,blank=True)
    fileimages=models.FileField(upload_to='hotelfile/',null=True,blank=True)
    rating=models.IntegerField(null=True,blank=True)
    budget=models.IntegerField(null=True,blank=True)

class tourismtable(models.Model):   
    Name=models.CharField(max_length=100,null=True,blank=True)
    image=models.FileField(upload_to='tourismfile/',null=True,blank=True)
    detail=models.CharField(max_length=500,null=True,blank=True)
    rating=models.IntegerField(null=True,blank=True)
    budget=models.IntegerField(null=True,blank=True)

class usertable(models.Model):
    loginid=models.ForeignKey(logintable,on_delete=models.CASCADE,null=True,blank=True)
    Name=models.CharField(max_length=100,null=True,blank=True)
    gender=models.CharField(max_length=500,null=True,blank=True)
    address=models.CharField(max_length=500,null=True,blank=True)
    email=models.CharField(max_length=500,null=True,blank=True)
    contact=models.IntegerField(null=True,blank=True)

class bookingtable(models.Model):
    DESTINATION=models.ForeignKey(destinationtable,on_delete=models.CASCADE,null=True,blank=True)
    USER=models.ForeignKey(usertable,on_delete=models.CASCADE,null=True,blank=True)
    date=models.IntegerField(null=True,blank=True)
    numberofperson=models.IntegerField(null=True,blank=True)
    status=models.CharField(max_length=100,null=True,blank=True)
    paymentmethod=models.CharField(max_length=500,null=True,blank=True)
    payment=models.IntegerField(null=True,blank=True)
    amount=models.IntegerField(null=True,blank=True)

class reviewtable(models.Model):
    USER=models.ForeignKey(usertable,on_delete=models.CASCADE,null=True,blank=True)
    review=models.CharField(max_length=500,null=True,blank=True)
    destination=models.CharField(max_length=500,null=True,blank=True)

class eventtable(models.Model):
    DESTINATION=models.ForeignKey(destinationtable,on_delete=models.CASCADE,null=True,blank=True)
    season=models.CharField(max_length=500,null=True,blank=True)

class packagetable(models.Model):
    DESTINATION=models.ForeignKey(destinationtable,on_delete=models.CASCADE,null=True,blank=True)
    name=models.CharField(max_length=100,null=True,blank=True)
    description=models.CharField(max_length=500,null=True,blank=True)
    duration=models.IntegerField(null=True,blank=True)
    amount=models.IntegerField(null=True,blank=True)

class offertable(models.Model):
    DESTINATION=models.ForeignKey(destinationtable,on_delete=models.CASCADE,null=True,blank=True)
    packagetable=models.ForeignKey(packagetable,on_delete=models.CASCADE,null=True,blank=True)
    date=models.IntegerField(null=True,blank=True)
    amount=models.IntegerField(null=True,blank=True)

class preferencetable(models.Model):
    destination=models.CharField(max_length=100,null=True,blank=True)
    intrest=models.CharField(max_length=500,null=True,blank=True)
    amount=models.IntegerField(null=True,blank=True)

class historytable(models.Model):
    DESTINATION=models.ForeignKey(destinationtable,on_delete=models.CASCADE,null=True,blank=True)
    USER=models.ForeignKey(usertable,on_delete=models.CASCADE,null=True,blank=True)
    date=models.IntegerField(null=True,blank=True)
   