"""Математична модель: зважений відбір місць + маршрут (найближчий сусід і 2-opt)."""
from math import radians, sin, cos, asin, sqrt

def distance(a, b):
    """Відстань за формулою гаверсинуса, км."""
    la1, lo1, la2, lo2 = map(radians, (a.lat, a.lon, b.lat, b.lon))
    h = sin((la2 - la1) / 2) ** 2 + cos(la1) * cos(la2) * sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371 * asin(sqrt(h))

def score(p, category, max_price):
    interest = 1 if category and p.category_id == category else 0
    return 0.4 * p.rating / 5 + 0.4 * interest + 0.2 * (1 - p.price / max(max_price, 1))

def length(route):
    return sum(distance(a, b) for a, b in zip(route, route[1:]))

def build_route(items):
    if not items: return []
    route, rest = [items[0]], list(items[1:])
    while rest:
        nxt = min(rest, key=lambda p: distance(route[-1], p))
        rest.remove(nxt); route.append(nxt)
    improved = True
    while improved:  # 2-opt
        improved = False
        for i in range(1, len(route) - 1):
            for j in range(i + 1, len(route)):
                new = route[:i] + route[i:j + 1][::-1] + route[j + 1:]
                if length(new) < length(route) - 1e-6:
                    route, improved = new, True
    return route

def plan_trip(places, days, budget, category=None):
    places = list(places)
    top = max((p.price for p in places), default=0)
    chosen, cost = [], 0
    for p in sorted(places, key=lambda p: score(p, category, top), reverse=True):
        if cost + p.price <= budget and len(chosen) < days * 3:
            chosen.append(p); cost += p.price
    result, day, used, prev = [], 1, 0, None
    for p in build_route(chosen):
        travel = distance(prev, p) * 1.3 / 60 if prev else 0  # 1.3 - звивистість доріг, 60 км/год
        if used and used + travel + p.hours > 10:
            day, used = day + 1, 0
        if day > days: break
        result.append({"day": day, "place": p, "travel": round(travel, 1)})
        used += travel + p.hours
        prev = p
    return result
