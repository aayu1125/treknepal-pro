from django.contrib import admin

from .models import Review, Trek, TrekDay, TrekPhoto, Wishlist


@admin.register(Trek)
class TrekAdmin(admin.ModelAdmin):
    list_display = ("name", "region", "difficulty", "duration_days", "max_altitude_m", "created_at")
    list_filter = ("region", "difficulty")
    search_fields = ("name", "region", "description")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("trek", "user", "rating", "created_at")
    list_filter = ("rating", "trek")
    search_fields = ("trek__name", "user__username", "comment")


@admin.register(TrekDay)
class TrekDayAdmin(admin.ModelAdmin):
    list_display = ("trek", "day_number", "title")
    list_filter = ("trek",)
    search_fields = ("title", "trek__name")


@admin.register(TrekPhoto)
class TrekPhotoAdmin(admin.ModelAdmin):
    list_display = ("trek", "caption")
    list_filter = ("trek",)


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ("user", "trek", "created_at")
    search_fields = ("user__username", "trek__name")
