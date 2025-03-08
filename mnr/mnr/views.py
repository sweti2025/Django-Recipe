from django.http import HttpResponse
from django.shortcuts import render

def homePage(request):
    return render(request, "mnr.html")

def ourRecipes(request):
    return render(request, "recipe.html")

def contact(request):
    return render(request, "contact.html")

def course(request, course):
    return HttpResponse(course)


    # data = {
    #     'title':'Home Page',
    #     'bdata': 'Welcome to mnr',
    #     'clist':['PHP','Java','Django'],
    #     'numbers':[10,20,30,40,50],
    #     'student_details':[
    #         {'name':'pradeep','phone':92698122},
    #         {'name':'testing','phone':92698122}
    #     ]
    # }