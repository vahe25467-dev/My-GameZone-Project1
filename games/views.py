from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, filters
from .models import Genre, Developer, Game, Player, Review
from django.db.models import Avg
from rest_framework.decorators import action
from rest_framework.response import Response
from .serializers import (
    GenreSerializer,
    DeveloperSerializer,
    GameSerializer,
    PlayerSerializer,
    ReviewSerializer,
)
from .filters import GameFilter


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class DeveloperViewSet(viewsets.ModelViewSet):
    queryset = Developer.objects.all()
    serializer_class = DeveloperSerializer


class GameViewSet(viewsets.ModelViewSet):
    serializer_class = GameSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = GameFilter
    search_fields = ['title']

    def get_queryset(self):
        return Game.objects.annotate(average_rating=Avg('reviews__rating'))

    @action(detail=False, methods=['get'], url_path='top-5')
    def top_five(self, request):
        top_games = self.get_queryset().filter(
            average_rating__isnull=False
        ).order_by('-average_rating')[:5]
        serializer = self.get_serializer(top_games, many=True)
        return Response(serializer.data)

class PlayerViewSet(viewsets.ModelViewSet):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class GameViewSet(viewsets.ModelViewSet):
    queryset = Game.objects.all()
    serializer_class = GameSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = GameFilter
    search_fields = ['title']