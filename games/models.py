from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Genre(models.Model):
    name = models.CharField(max_length=100)


class Developer(models.Model):
    name = models.CharField(max_length=150)
    country = models.CharField(max_length=100)


class Game(models.Model):
    title = models.CharField(max_length=200)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    developer = models.ForeignKey(Developer, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    release_date = models.DateField()


class Player(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    favorites = models.ManyToManyField(Game, blank=True)


class Review(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='reviews')
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )
    comment = models.TextField(blank=True)