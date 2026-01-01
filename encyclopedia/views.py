from django.shortcuts import render, redirect
import markdown2
from django.urls import reverse
import random
from random import choice 

from . import util

def convert_md_to_html(title):
    content = util.get_entry(title)
    markdowner = markdown2.Markdown()
    if content == None:
        return None
    else:
        return markdowner.convert(content)

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    content_md = util.get_entry(title)
    
    if content_md is None:
        return render(request, "encyclopedia/error.html", {
            "message": f"The requested page '{title}' was not found."
     })
    
    # Convert Markdown to HTML for display
    content_html = markdown2.markdown(content_md)
    
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": content_html
    })

def search(request):
    query = request.GET.get('q', '').strip()

    if not query:
        return redirect("index") 

    all_entries = util.list_entries() 

    for entry in all_entries:
        if entry.lower() == query.lower():
            return redirect (reverse("entry", args=[entry]))

    matching_entries = [
        entry for entry in all_entries if query.lower() in entry.lower()
    ]

    return render(request, "encyclopedia/search.html", {
        "entries": matching_entries,
        "query": query
    })

def create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        if util.get_entry(title) is not None:
            return render(request, "encyclopedia/error.html", {
                "message": f"Error: An encyclopedia entry with '{title}' already exists."
            })

        util.save_entry(title, content)
        return redirect("entry", title=title)

    return render(request, "encyclopedia/create.html")

def edit(request, title):
    if request.method == "POST":
        content = request.POST.get("content")

        util.save_entry(title, content)
        return redirect("entry", title=title)

    content = util.get_entry(title)

    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "content": content
    })

def random(request):
    entries = util.list_entries()

    return redirect("entry", title=choice(entries))