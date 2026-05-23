from django.shortcuts import render, get_object_or_404, redirect
from django.forms import modelform_factory

from .models import Meeting, Room
from .forms import MeetingForm

def detail(request, id):
    meeting = get_object_or_404(Meeting, pk=id)
    return render(request, 'meetings/detail.html', context={"meeting":meeting})


def rooms_list(request):
    return render(request, 'meetings/rooms_list.html', context={"rooms":Room.objects.all()})

# MeetingForm = modelform_factory(Meeting, exclude=[])

def new(request):
    if request.method=="POST":
        form = MeetingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("welcome")
    else:
        form = MeetingForm()

    return render (request, 'meetings/new.html', {'form': form})
# views.py

# views.py

from django.shortcuts import render
from django.http import HttpResponse

def set_session(request):
    request.session['username'] = 'john_doe'
    return HttpResponse("Session data set")

def get_session(request):
    username = request.session.get('username', 'Guest')
    return HttpResponse(f"Hello, {username}")

def delete_session(request):
    try:
        del request.session['username']
    except KeyError:
        pass
    return HttpResponse("Session data cleared")

