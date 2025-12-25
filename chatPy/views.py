from django.shortcuts import render, redirect
from .models import *
from django.http import HttpResponse , JsonResponse

# Create your views here.
def home(request):
    return  render(request, 'home.html')
#fonction sur le room recuperation des donne sur room
def room(request, room):
    username = request.GET.get('username')
    room_details = Room.objects.get(name=room)
    return render (request, 'room.html', {
        'username' : username ,
        'room' : room ,
        'room_details' : room_details
    })
#fonction sur la verification des donne du room  
def checkview(request):
    room = request.POST['room_name']
    username = request.POST['username']

    if Room.objects.filter(name = room).exists():
        return redirect('/'+ room + '/?username=' + username)
    else:
        new_room = Room.objects.create(name = room)
        new_room.save()
        return redirect('/'+ room +'/?username='+username)
#fonction sur le button send pour envoyer des message
def send(request):
    message = request.POST['message']
    username = request.POST['username']
    room_id = request.POST['room_id']

    new_message =  Message.objects.create(value=message,user=username,room=room_id)
    new_message.save()
    return HttpResponse('Message envoyee')
#fonction pour la recuperation des message envoye
def getMessages(request, room):
    room_details= Room.objects.get(name=room)
    messages= Message.objects.filter(room= room_details.id).order_by('date')
    return JsonResponse(({"messages":list(messages.values())}))

