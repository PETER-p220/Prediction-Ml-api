from django.shortcuts import render


posts=[
    {
        'name': 'Petram',
        'age': 25,
        'gender': 'male',
    },
     {
        'name': 'Future',
        'age': 22,
        'gender': 'male',
    }
]
def home(request):
    context={
        'posts': posts
    }
    return render(request, 'blog/home.html',context)
def about(request):
    return render(request, 'blog/about.html')
def contact(request):
    return render(request, 'blog/contact.html')
