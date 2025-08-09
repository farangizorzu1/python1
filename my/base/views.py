from django.shortcuts import render
from .models import Room 
# from django.http import HttpResponse

# rooms=[
#     {'id' : 1, 'name' :'Lets Learn python !' },
#     {'id' : 2, 'name' :'Design eith me' },
#     {'id' : 3, 'name' :'Frontend developers' },
# ]

def home(request):
    rooms=Room.objects.all()
    context={'rooms': rooms}
    return render(request, 'base/home.html', context)

def room(request, pk):
    room=Room.objects.get(id=pk)
    # room=None
    # for i in rooms:
    #     if i['id'] == int(pk):
    #         room=i
    #         break
    context={'room' :room}
    return render(request, 'base/room.html', context)
 