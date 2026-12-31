from django.test import TestCase
from .models import Region, Category, Place
from .planner import plan_trip

class PlannerTest(TestCase):
    def setUp(self):
        r, c = Region.objects.create(name="Тест"), Category.objects.create(name="Замки")
        for i in range(5):
            Place.objects.create(name=f"П{i}", region=r, category=c, lat=49 + i / 100, lon=24, price=100)

    def test_budget(self):
        self.assertLessEqual(len(plan_trip(Place.objects.all(), 2, 250)), 2)

    def test_days(self):
        self.assertTrue(all(x["day"] == 1 for x in plan_trip(Place.objects.all(), 1, 10000)))
