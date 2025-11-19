from django.shortcuts import render, redirect
from . models import Contact
from django.core.mail import EmailMessage, send_mail
from django.template.loader import render_to_string
from django.contrib import messages

def contact(request):
    contacts = Contact.objects.all()
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        number = request.POST.get('number')
        message = request.POST.get('message')
        
        Contact.objects.create(
            name = name,
            email = email,
            number = number,
            message = message,
        )
        
        subject = f"Contact for {message[:10]}"
        message = render_to_string('contact/message.txt', {
            'name' : name,
            'email' : email,
            'number' : number,
            'message' : message,  
        })
        from_email = 'lopxans@gmail.com'
        recipient_list = [email, 'lopxans@gmail.com']
        msg = EmailMessage(subject, message, from_email, recipient_list)
        msg.send(fail_silently=True)
        
        messages.success(request, 'Your messagge send successfully. ')
        return redirect('contact')

    return render(request, 'contact/contact.html', {'contacts': contacts})


