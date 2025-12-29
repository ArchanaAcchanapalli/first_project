from django.contrib import admin

# Register your models here.
from .models import Topic,webpage
admin.site.register(Topic)
admin.site.register(webpage)