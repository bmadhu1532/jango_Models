from django.contrib import admin

from models_app.models import Rating, Resturant, Sale

# Register your models here.
admin.site.register(Resturant)
admin.site.register(Rating)
admin.site.register(Sale)     