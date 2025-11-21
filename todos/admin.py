from django.contrib import admin
from .models import Author, GeneralInfo,Services,Testimonials,Freq,Contact,Blog

# Register your models here.


class GeneralInfoAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'location', 'email')
admin.site.register(GeneralInfo, GeneralInfoAdmin)

class ServicesAdmin(admin.ModelAdmin):
    list_display=('title','discription')
admin.site.register(Services,ServicesAdmin)


@admin.register(Testimonials)
class TestimonialaAdmin(admin.ModelAdmin):
    list_display=('name','job','display_star')

    def display_star(self,obj):
        return '★' * obj.rating
    display_star.short_description = 'Rating'

@admin.register(Freq)
class FreqAdmin(admin.ModelAdmin):
    list_display=['question']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display=['name', 'email', 'is_success', 'is_error']

    def has_add_permission(self,request, obj=None):
        return False
    def has_change_permission(self,request, obj=None):
        return False
    def has_delete_permission(self,request, obj=None):
        return False
    
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display=['title','category','author','created_at',]

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display=['first_name','last_name','country','joined_at']






