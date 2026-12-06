from django.db.models import Count, Max, Min
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import TemplateView

from blog.models import Post
from treks.models import Trek

from .forms import ContactForm
from .models import FAQ


class HomeView(TemplateView):
    template_name = "home.html"


class TrekListView(TemplateView):
    template_name = "treks/list.html"


class BlogListView(TemplateView):
    template_name = "blog/list.html"


class LoginView(TemplateView):
    template_name = "login.html"


def trek_detail(request, slug):
    # Loaded here so the page gets a proper <title>, meta description and 404.
    trek = get_object_or_404(Trek, slug=slug)
    return render(request, "treks/detail.html", {"trek": trek})


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, status=Post.PUBLISHED)
    return render(request, "blog/detail.html", {"post": post})


def about(request):
    # Numbers shown on the About Us page, counted from the database.
    numbers = Trek.objects.aggregate(
        total=Count("id"), highest=Max("max_altitude_m"),
        shortest=Min("duration_days"), longest=Max("duration_days"),
    )
    context = {
        "numbers": numbers,
        "region_count": Trek.objects.values("region").distinct().count(),
        "post_count": Post.objects.filter(status=Post.PUBLISHED).count(),
    }
    return render(request, "about.html", context)


def contact(request):
    form = ContactForm()
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/contact/?sent=1")  # redirect so a refresh does not send it twice
    return render(request, "contact.html", {"form": form, "sent": request.GET.get("sent")})


def faq(request):
    return render(request, "faq.html", {"faqs": FAQ.objects.all()})


def wishlist(request):
    return render(request, "wishlist.html")


def page_not_found(request, exception):
    return render(request, "404.html", status=404)
