from django.contrib import admin
from main.models import GenaralInfo, Services, Testimonial, FAQ, ContactFormLog, Blog, Author

# Register your models here.


@admin.register(GenaralInfo)
class GenaralInfoAdmin(admin.ModelAdmin):
    list_display = [
        'company_name',
        'location',
        'email',
        'phone',
        'open_hours'
    ]


@admin.register(Services)
class ServicesAdmin(admin.ModelAdmin):
    pass




@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    
    list_display = [
        'username',
        'user_job_title',
        'display_rating_count',
    ]

    def display_rating_count(self, obj):
        return '*' * obj.rating_count
    
    display_rating_count.short_description = 'Rating'



@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    
    list_display = [
        'question',
        'answer'
    ]
    

@admin.register(ContactFormLog)
class ContactFormLogAdmin(admin.ModelAdmin):
    list_display = [
        'email',
        'is_success',
        'is_error',
        'action_time',
    ]
    
    def has_add_permission(self, request, obj=None):
        return False
    
    
    def has_change_permission(self, request, obj=None):
        return False
    
    
    def has_delete_permission(self, request, obj=None):
        return False
    
    

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = [
        'author',
        'categories',
        'title',
        'blog_image',
        'created_at',
    ]
    
    
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    pass