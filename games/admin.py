from django.contrib import admin
from .models import Genre, Developer, Game, Player, Review

admin.site.register(Genre)
admin.site.register(Developer)
admin.site.register(Game)
admin.site.register(Player)
admin.site.register(Review)