from django.core.management.base import BaseCommand
from trips.models import Region, Category, Place
DATA = """Софійський собор|Київ|Храми|50.4529|30.5143|150
Києво-Печерська лавра|Київ|Храми|50.4347|30.5573|150
Площа Ринок|Львівська|Міста|49.8419|24.0315|0
Олеський замок|Львівська|Замки|49.9683|24.8956|100
Кам’янець-Подільська фортеця|Хмельницька|Замки|48.6736|26.5637|120
Бакота|Хмельницька|Природа|48.5920|26.9960|50
Хотинська фортеця|Чернівецька|Замки|48.5222|26.4983|100
Замок Паланок|Закарпатська|Замки|48.4314|22.6878|100
Ужгородський замок|Закарпатська|Замки|48.6214|22.3064|80
Озеро Синевир|Закарпатська|Природа|48.6172|23.6844|60
Говерла|Івано-Франківська|Природа|48.1601|24.5003|60
Парк «Софіївка»|Черкаська|Природа|48.7636|30.2233|150"""

class Command(BaseCommand):
    def handle(self, *args, **options):
        for line in DATA.splitlines():
            name, region, cat, lat, lon, price = line.split("|")
            Place.objects.get_or_create(name=name, defaults=dict(
                region=Region.objects.get_or_create(name=region)[0],
                category=Category.objects.get_or_create(name=cat)[0],
                lat=float(lat), lon=float(lon), price=int(price)))
