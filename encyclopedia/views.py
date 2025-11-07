from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django import forms
from django.db import models
from . import util
import random
import markdown2



#Form info. for the html pages
class NewAddForm(forms.Form):
	newName = forms.CharField(label="Title of New Wiki Entry")
	newEntry = forms.CharField(widget=forms.Textarea(attrs={'rows': 
10, 'style': "width:100%;"}), label="Description")

class EditForm(forms.Form):
	  newEntry = forms.CharField(widget=forms.Textarea(attrs={'rows': 
10, 'style': "width:100%;"}),label="Edit Description")
	  title = forms.CharField(widget=forms.HiddenInput())


#random link info.
def random_entry(request):
	pages = util.list_entries()
	random_page = random.choice(pages)	
	page = util.get_entry(random_page)
	name = random_page
	page_convert = markdown2.markdown(page)
	return render(request, "encyclopedia/title.html", {
            "page": page_convert,
            "name": name
        })


#the main home page
def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


#editing each entry link
def edit_page(request, name):    
     page = {util.get_entry(name)}
     initial_data = {
	'newEntry': page,
	'title': name}
      
     return render(request, "encyclopedia/edit.html", {
	"form": EditForm(initial=initial_data),
	"page": page,
	"name": name
     })


def my_entry(request):
  content = request.POST.get('newEntry','')
  title = request.POST.get('newName','')
  page = {util.get_entry(f'{title}')}
  error = 'Ooops there is already an entry'
  
   
  if page == {None}:
   {util.save_entry(title, content)}
   content_convert = markdown2.markdown(content) 
   return render(request, "encyclopedia/newpage.html", {'title':title, 'content':content_convert})
  else:
   return render(request, "encyclopedia/title.html", {"name":title, "error":error})


def add_edit(request):
  content = request.POST.get('newEntry', '')
  title = request.POST.get('title', '')
  
  {util.save_entry(title, content)}
  return render(request, "encyclopedia/newpage.html", {'title':title, 'content':content})



# Adding or editting entry
def add(request):
#  content = request.POST.get('page','')
#  title = request.POST.get('title','')
#  page = {util.get_entry(f'{title}')}


#  if request.method == "POST":
#  {util.save_entry(f'{title}', f'{content}')}
#  return render(request, "encyclopedia/newpage.html", {'title':title, 
#'content':content})
      return render(request, "encyclopedia/add.html", {"form": NewAddForm()})
   


#If user puts entry name in address line after wiki
def wikientry(request, name):  
   page = util.get_entry(name)
   error = 'Oooops No Entry Found'
   
   if page == None:
       return render(request, "encyclopedia/title.html", {"name":name, "error":error})
   else:
       page_convert = markdown2.markdown(page)
       return render(request, "encyclopedia/title.html", {"name":name, "page":page_convert})
 

#this is the search view
def wiki_search(request):
    query = request.GET['inSearch']
    list = []
#    page = {util.get_entry(f'{query}')}
    page = util.get_entry(query)
    error = 'There is NO wiki entry found.'
#    page_convert = markdown2.markdown(page)
    print(query)
    print(page)

    if page != None:
      try:
        page_convert = markdown2.markdown(page)
        return render(request, "encyclopedia/title.html", {"name":query, "page":page_convert})
  #      return HttpResponse(util.get_entry(query))
      except:
        return render(request, "encyclopedia/title.html", {
                        "name": query, "error": error}) 
    else:
       return render(request, "encyclopedia/search.html", {
                        "query": query,
			"entries": util.list_entries(),
			"list": list, 
			"error": error,
			"page": page
	})
