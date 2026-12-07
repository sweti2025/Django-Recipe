from django.shortcuts import redirect, render

FACEBOOK_URL = "https://www.facebook.com/malas.niramish.rannaghor"
INSTAGRAM_URL = "https://www.instagram.com/malas.niramish.rannaghor/"
YOUTUBE_URL = "https://www.youtube.com/@malas.niramish.rannaghor"

# Titles are taken from the video titles on her YouTube channel.
RECIPES = [
    {"title": "Basant Panchami Special Fried Rice", "image": "fry.jpg", "video": "Gsn4qnl8wOU"},
    {"title": "Potato Ball Curry", "image": "pot.jpg", "video": "i9IyTQPMgDo"},
    {"title": "Fulkopi Karaisuti Alur Singara", "image": "snack.jpg", "video": "AODUe7MNjZE"},
    {"title": "Chowmin Pasta in 2 Minutes", "image": "pasta.jpg", "video": "KUWFFd2drTs"},
    {"title": "Palang Shaak er Pokora", "image": "palang.jpg", "video": "zSLUEbRFsaE"},
    {"title": "Badhakopir Porota", "bn": "নিরামিষ বাঁধাকপির পরোটা", "image": "band.jpg", "video": "IrK9b8ClXBs"},
    {"title": "Mix Veg", "image": "mixveg.jpg", "video": "2iBkZop0GZk"},
    {"title": "Palang Shaak er Bhorta", "bn": "সম্পূর্ণ নিরামিষ পালং শাকের ভর্তা", "image": "bhorta.jpg", "video": "iTQRFuHNouw"},
    {"title": "Badhakopir Pakora", "bn": "নিরামিষ মুচমুচে বাঁধাকপির পকোড়া", "image": "bandpakora.jpg", "video": "bljMnllZnyg"},
    {"title": "Alu Fulkopi Bhaja", "bn": "আলু ফুলকপির ভাজা", "image": "alufulfry.jpg", "video": "e73LW9UruTs"},
]


def homePage(request):
    return render(request, "home.html", {
        "recipes": RECIPES,
        "facebook_url": FACEBOOK_URL,
        "instagram_url": INSTAGRAM_URL,
        "youtube_url": YOUTUBE_URL,
    })


def ourRecipes(request):
    return redirect("/#recipes", permanent=False)


def contact(request):
    return redirect("/#follow", permanent=False)
