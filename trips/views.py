from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from .models import Place, Region, Category, Trip, TripStop
from .planner import plan_trip

def number(value, default, low, high):
    try: return min(max(int(value), low), high)
    except (TypeError, ValueError): return default

def markers(places):
    return [{"name": p.name, "lat": p.lat, "lon": p.lon} for p in places]

def filtered(q):
    qs = Place.objects.select_related("region", "category").filter(region__restricted=False)
    if q.get("region", "").isdigit(): qs = qs.filter(region_id=q["region"])
    return qs

def context(request, **extra):
    return {"regions": Region.objects.filter(restricted=False), "categories": Category.objects.all(), "q": request.GET, **extra}

def places(request):
    qs = filtered(request.GET)
    if request.GET.get("category", "").isdigit(): qs = qs.filter(category_id=request.GET["category"])
    if request.GET.get("text"): qs = qs.filter(name__icontains=request.GET["text"])
    return render(request, "places.html", context(request, places=qs, markers=markers(qs)))

def plan(request):
    if request.method == "POST":
        if not request.user.is_authenticated: return redirect("login")
        trip = Trip.objects.create(user=request.user, title=request.POST.get("title") or "Моя подорож")
        for n, item in enumerate(request.POST.getlist("stop")):
            day, pk = item.split(":")
            TripStop.objects.create(trip=trip, day=int(day), place_id=int(pk), order=n)
        return redirect("saved")
    route = []
    if "days" in request.GET:
        cat = request.GET.get("category", "")
        route = plan_trip(filtered(request.GET), number(request.GET["days"], 2, 1, 14),
                          number(request.GET.get("budget"), 1000, 0, 10**6), int(cat) if cat.isdigit() else None)
    return render(request, "plan.html", context(request, route=route, markers=markers(r["place"] for r in route)))

@login_required
def saved(request):
    trips = Trip.objects.filter(user=request.user).prefetch_related("stops__place").order_by("-created")
    return render(request, "saved.html", {"trips": trips})

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save()); return redirect("places")
    return render(request, "registration/form.html", {"form": form, "title": "Реєстрація"})
from django.shortcuts import get_object_or_404
from .planner import distance

@login_required
def report(request, pk):
    trip = get_object_or_404(Trip, pk=pk, user=request.user)
    rows, prev, km, cost = [], None, 0, 0
    for stop in trip.stops.select_related("place__region"):
        leg = distance(prev, stop.place) if prev else 0
        km += leg
        cost += stop.place.price
        rows.append({"stop": stop, "leg": round(leg)})
        prev = stop.place
    return render(request, "report.html",
                  {"trip": trip, "rows": rows, "km": round(km), "cost": cost})
@login_required
def delete_trip(request, pk):
    trip = get_object_or_404(Trip, pk=pk, user=request.user)
    if request.method == "POST":
        trip.delete()
    return redirect("saved")
def place_detail(request, pk):
    place = get_object_or_404(Place, pk=pk, region__restricted=False)
    return render(request, "place.html", {"place": place, "markers": markers([place])})