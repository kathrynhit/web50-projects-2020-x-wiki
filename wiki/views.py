from django.shortcuts import render
from django.http import HttpResponse
          

def CSS(request):
          return HttpResponse({util.get_entry("CSS")
    })
def Django(request):
          return HttpResponse({util.get_entry("Django")
    })
def Git(request):
          return HttpResponse({util.get_entry("Git")
    })
def HTML(request):
          return HttpResponse({util.get_entry("HTML")
    })
def Python(request):
          return HttpResponse({util.get_entry("Python")
    })

