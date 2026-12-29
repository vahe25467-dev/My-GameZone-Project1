from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    GenreViewSet,
    DeveloperViewSet,
    GameViewSet,
    PlayerViewSet,
    ReviewViewSet,
)

router = DefaultRouter()
router.register('genres', GenreViewSet)
router.register('developers', DeveloperViewSet)
router.register('games', GameViewSet)
router.register('players', PlayerViewSet)
router.register('reviews', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
]