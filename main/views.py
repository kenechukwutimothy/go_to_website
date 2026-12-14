from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.contrib import messages
from company import settings
from django.template.loader import render_to_string
from django.utils import timezone
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from main.models import GenaralInfo, Services, Testimonial, FAQ, ContactFormLog, Blog

# Create your views here.
def index(request):
    general_info = GenaralInfo.objects.first()
    
    services = Services.objects.filter()
    
    testimonials = Testimonial.objects.all()
    
    faq = FAQ.objects.all()
    
    recent_blogs = Blog.objects.all().order_by('-created_at')[:3]
    
    default_value = ''
    
    context = {
        # General info
        'company_name': getattr(general_info, 'company_name', default_value),
        'location':  getattr(general_info, 'location', default_value),
        'email': getattr(general_info, 'email', default_value),
        'phone': getattr(general_info, 'phone', default_value),
        'open_hours': getattr(general_info, 'open_hours', default_value),
        'video_url': getattr(general_info, 'video_url', default_value),
        'twitter_url':getattr(general_info, 'twitter_url', default_value),
        'instagram_url': getattr(general_info, 'instagram_url', default_value),
        'facebook_url': getattr(general_info, 'facebook_url', default_value),
        'linkedin_url': getattr(general_info, 'linkedin_url', default_value),
        'recent_blogs':recent_blogs,
        
        # services
        'services': services,
        
        # testimonials
        'testimonials':testimonials,
        
        # faq
        'faq':faq,
        
        
    }
    return render(request, 'main/index.html',context)



def contact_form(request):
    
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        
        context = {
            'name':name,
            'email':email,
            'subject':subject,
            'message':message,
        }
        html_content = render_to_string('email/email.html',context)
        
        is_success = False
        is_error = False
        error_message = ''
        
        try:
            send_mail(
                subject=subject,
                message= f'{name} - {email} - {message}',
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=False,
            )
            
        except Exception as e:
            is_error = True
            error_message = str(e)
            messages.warning(request, 'couldnt complete email process')  
            return redirect('index')  
        else:
            ContactFormLog.objects.create(
                name = name,
                email = email,
                subject = subject,
                message = message,
                action_time = timezone.now(),
                is_success= is_success,
                is_error = is_error,
                error_message = error_message,
            )
            is_success = True

            messages.success(request, 'You have submitted contact form successfully')
            return redirect('index')
        
    else:
        messages.warning(request, 'An Error Occured')
        return redirect('index')
        



def blog_detail(request, blog_id):
    blog = Blog.objects.get(id=blog_id)
    recent_blogs = Blog.objects.all().exclude(id=blog_id).order_by('-created_at')[:2]
    
    
    context = {
        'blog':blog,
        'recent_blogs':recent_blogs,
    }
    return render(request, 'main/blog_detail.html', context)



def blogs(request):
   all_blogs = Blog.objects.all().order_by('-created_at')
   blogs_per_page = 2
   paginator = Paginator(all_blogs, blogs_per_page)
   
   page = request.GET.get('page')
   try:
        blogs = paginator.page(page)
   except PageNotAnInteger:
       blogs = paginator.page(1)
   except EmptyPage:
       blogs = paginator.page(paginator.num_pages)
   
   context ={
      'blogs':blogs
   }
   return render(request, 'main/blogs.html', context)
