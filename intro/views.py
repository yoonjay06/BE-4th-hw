from django.shortcuts import render

def hello(request, name, age, intro, tags):
    context = {
        "name": "수현",
        "age": 20,
        "intro": "저를소개합니다람쥐",
        "tags": ["Django", "Python", "Git"]
    }
    return render(request, "intro/card.html", context)
