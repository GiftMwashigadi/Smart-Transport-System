from django.contrib import admin
from .models import Route, Note, UserPreference

# Register your models here.
admin.site.register(Route)
admin.site.register(Note)
admin.site.register(UserPreference)
