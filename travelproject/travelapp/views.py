
from django.http import HttpResponse


from django.shortcuts import redirect, render
from django.views import View

from travelapp.serilalsers import *
from rest_framework.views import APIView

from .form import *

from .models import *

# Create your views here.
class loginview(View):
    def get(self,request):
        
        return render(request,"administration/login.html")
    def post(self,request):
        username=request.POST.get('username')
        password=request.POST.get('password')
        try:
            obj=logintable.objects.get(username=username,password=password)
            request.session['user_id']=obj.id
            if obj.type =='admin':
                return HttpResponse('''<script>alert("login sucessful");window.location='homepage'</script>''')
            else:
                return HttpResponse('''<script>alert("login unsuccessful");window.location='/'</script>''')
        except logintable.DoesNotExist:
            return HttpResponse('''<script>alert("invalid credentials");window.location='/'</script>''')
    
class adddestination(View):
    def get(self,request):

        return render(request,"administration/adddestination.html")

    def post(self,request):
        c=destinationform(request.POST,request.FILES)
        if c.is_valid():
            c.save()
            return redirect('/destination')

class viewdestination(View):
    def get(self,request):
        c=destinationtable.objects.all()
        return render(request,"administration/viewdestination.html",{'destination':c})

class addhotel(View):
    def get(self,request):
        return render(request,"administration/addhotel.html")
    
    def post(self,request):
        c=hotelform(request.POST, request.FILES)
        if c.is_valid():
            c.save()
            return redirect('/hotel')

    
class viewhotel(View):
    def get(self,request):
        c=hoteltable.objects.all()

        return render(request,"administration/viewhotel.html",{'hotel':c})   

class addtourism(View):
    def get(self,request):
        
        
        return render(request,"administration/addtourism.html")
    
    def post(self,request):
        c=tourismform(request.POST,request.FILES)
        if c.is_valid():
            c.save()
            return redirect('/tourism')

    
class viewtourism(View):
    def get(self,request):
        c=tourismtable.objects.all()

        return render(request,"administration/viewtourism.html",{'tourism':c})   


    
class viewuser(View):
    def get(self,request):
        c=usertable.objects.all()

        return render(request,"administration/viewuser.html",{'user':c})   
     

    
class viewbooking(View):
    def get(self,request):
        c=bookingtable.objects.all()

        return render(request,"administration/viewbooking.html",{'booking':c})   

class addreview(View):
    def get(self,request):

        return render(request,"administration/addreview.html")

    def post(self,request):
        c=reviewform(request.POST)
        if c.is_valid():
            c.save()
            return redirect('/review')

    
class viewreview(View):
    def get(self,request):
        c=reviewtable.objects.all()

        return render(request,"administration/viewreview.html",{'review':c})

class addevent(View):

    def get(self, request):

        destination = destinationtable.objects.all()

        return render(request, "administration/addevent.html", {
            'destination': destination
        })

    def post(self, request):

        dest = request.POST.get('destination')
        season = request.POST.get('season')

        destination = destinationtable.objects.get(id=dest)

        obj = eventtable()
        obj.DESTINATION = destination
        obj.season = season
        obj.save()

        return redirect('/event')

class viewevent(View):

    def get(self, request):

        event = eventtable.objects.all()

        return render(request, "administration/viewevent.html", {
            'event': event
        })    


    
class viewevent(View):
    def get(self,request):
        c=eventtable.objects.all()

        return render(request,"administration/viewevent.html",{'event':c})  
     
class viewhomepage(View):
    def get(self,request):

        return render(request,"administration/homepage.html") 

class deletebooking(View):
    def get(self,request,id):
        c=bookingtable.objects.get(id=id)
        c.delete()
        return redirect('/booking')

class deleteevent(View):
    def get(self,request,id):
        c=eventtable.objects.get(id=id)
        c.delete()
        return redirect('/event')
    
      

####################################Api#############################


class register(APIView):
    def post(self,request):
        user_serial=usertableserilalsers(data=request.data)
        login_serial=logintableserilalsers(data=request.data)
        data_valid=user_serial.is_valid()
        login_valid=login_serial.is_valid()
        if data_valid and login_valid:
            login_profile=login_serial.save(type='user')
            user_serial.save()


    