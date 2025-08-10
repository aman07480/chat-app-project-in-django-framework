from django.shortcuts import render, redirect
from .models import Message
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# Default redirect to a fixed username (e.g., "aman")
def default_chat_redirect(request):
    return redirect('/chat/aman/')

@login_required
def chat_view(request, username):
    try:
        other_user = User.objects.get(username=username)
    except User.DoesNotExist:
        return redirect('home')  # make sure 'home' path exists

    room_name = f"chat_{username}"

    # Get all messages between the logged-in user and the other user
    messages = Message.objects.filter(
        sender=request.user, receiver=other_user
    ) | Message.objects.filter(
        sender=other_user, receiver=request.user
    )

    messages = messages.order_by('timestamp')

    if request.method == 'POST':
        content = request.POST.get('content','')
        if content.strip():  # avoid empty messages
            Message.objects.create(
                sender=request.user,
                receiver=other_user,
                content=content.strip()
            )
        return redirect('chat', username=username)

    return render(request, 'chat_room.html', {
        'messages': messages,
        'other_user': other_user,
        'room_name': room_name
    })
