from django.shortcuts import render



movies = [
    {
        "title": "Inception",
        "year": 2010,
        "genre": "Sci-Fi"
    },
    {
        "title": "Titanic",
        "year": 1997,
        "genre": "Romance"
    },
    {
        "title": "Avatar",
        "year": 2009,
        "genre": "Action"
    }
]

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def movie_list(request):
    return render(request, 'movie_list.html', {'movies': movies})
