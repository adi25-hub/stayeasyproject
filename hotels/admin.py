from django.contrib import admin
from .models import Hotel, HotelGallery, Review

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'owner', 'rating', 'approved', 'created_at')
    list_filter = ('city', 'approved', 'created_at')
    search_fields = ('name', 'city', 'description')
    list_editable = ('approved',)
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'city', 'address', 'description', 'image')
        }),
        ('Owner & Rating', {
            'fields': ('owner', 'rating', 'approved')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(HotelGallery)
class HotelGalleryAdmin(admin.ModelAdmin):
    list_display = ('hotel', 'caption', 'uploaded_at')
    list_filter = ('hotel', 'uploaded_at')
    search_fields = ('hotel__name', 'caption')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('hotel', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('hotel__name', 'user__username', 'comment')
    readonly_fields = ('created_at',)
