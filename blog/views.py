from django.shortcuts import render
from django.http import HttpResponse

posts: list[dict] = [
    {
        "author": "Yoan Fornari",
        "title": "How to install passbolt locally",
        "content": "In this post, we'll go through the steps to install Passbolt locally for testing and development.",
        "date_posted": "jeudi x septembre 2025"
    },
    {
        "author": "Jane Doe",
        "title": "Understanding Django Signals",
        "content": "Django signals allow certain senders to notify a set of receivers when some action has taken place.",
        "date_posted": "jeudi x septembre 2025"
    }
]


# Create your views here.
def home(request) -> HttpResponse:
    """Home page view."""
    context = {
        "posts": posts,
        "title": "Home"
    }
    return render(request=request, template_name="blog/home.html", context=context)


def about(request) -> HttpResponse:
    """About page view."""
    return render(request=request, template_name="blog/about.html", context={"title": "About Us"})
