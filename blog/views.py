from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse 
def post_details(request,post_id):
    return HttpResponse(f"<h1>show blog post :{post_id}<h1>")

def user_profile(request,ussername):
    return HttpResponse(f"<h1>profile user:{ussername}<h1>")

def article_year(request,year):
    return HttpResponse(f"<h1>article year:{year}<h1>")
def home(request):
    context={
        "name":"huzaifa",
        "age":20,
        "hobbies":["cricket","football","coding"],
         "blog":{
             "title":"django template intro......",
             "content":"<b>django is a pythoeploy</b>",
             "created at":datetime(2025,8,10,30),
         },
         "empty_value":None,
    }
    return render(request,"blog/home.html",context)

    
