from django.shortcuts import get_object_or_404, redirect, render
from .models import (GeneralInfo,Services,Testimonials,Freq,Contact,Blog,Author)
from django.http import HttpResponse
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from django.contrib import messages
from django.utils import timezone
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger




def index(request):
    info=GeneralInfo.objects.first()
    service=Services.objects.all()
    testimonial=Testimonials.objects.all()
    frequent=Freq.objects.all()
    recent_blog=Blog.objects.all().order_by('-created_at')[:3]
    default=""
    context={
        'Name': getattr(info,"company_name",default),
        'Location': getattr(info,"location",default),
        'Email': getattr(info,"email",default),
        'OpenHours': getattr(info,"open_hours",default),
        'VideoURL': getattr(info,"video_url",default),
        'TwitterURL': getattr(info,"twitter_url",default),
        'FacebookURL': getattr(info,"facebook_url",default),
        'InstagramURL': getattr(info,"instagram_url",default),
        'LinkdinURL': getattr(info,"linkdin_url",default),
        'Phone': getattr(info,"phone",default),
        'service':service,
        "testimonial":testimonial,
        "frequent":frequent,
        'recent_blog':recent_blog,

    }
    

    return render(request,"index.html",context)
    
def contact(request):
    if request.method=='POST':
        name=request.POST['name']
        email=request.POST['email']
        subject=request.POST['subject']
        message=request.POST['message']
        context={
            'name':name,
            'email':email,
            'subject':subject,
            'message':message,
        }
        html_content=render_to_string('email.html',context)
        is_error=False
        is_success=False
        error_message = ""
        try:
            send_mail(
                subject=subject,
                message=None,
                html_message=html_content,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=False,

            )
        except Exception as e:
            is_error=True
            error_message=str(e)
            messages.error(request, 'An error occurred while sending your message. Please try again later.')
        else:
            is_success=True
            messages.success(request, 'Your message has been sent successfully!')

        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message,
            action=timezone.now(),
            is_success=is_success,
            is_error=is_error,
            error_message=error_message
            
        )

    return redirect('home')

def blog_detail(request,pk):
    blog=get_object_or_404(Blog,pk=pk)
    recent_blog=Blog.objects.all().exclude(pk=pk).order_by('-created_at')[:2]
    context={
        'blog':blog,
        'recent_blog':recent_blog
    }
    return render(request,"blog-details.html",context)

def blogs(request):
    all_blogs=Blog.objects.all().order_by('-created_at')
    paginator=Paginator(all_blogs,3)
    page=request.GET.get('page')
    try:
        blogs=paginator.page(page)
    except PageNotAnInteger:
        blogs=paginator.page(1)
    except EmptyPage:
        blogs.paginator.page(paginator.num_pages)


    context={
        'blogs':blogs
    }
    return render(request,'blog.html',context)