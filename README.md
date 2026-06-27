# Django Uy Ishi 001

Django uy vazifasi — PDF dagi barcha talablar bo'yicha.

## O'rnatish

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## URL manzillar

| URL | View |
|-----|------|
| http://127.0.0.1:8000/uyishi/ | uyishi_list |
| http://127.0.0.1:8000/dars/ | dars_list |
| http://127.0.0.1:8000/telefon/ | telefon_list |
| http://127.0.0.1:8000/komputer/ | komputer_list |
| http://127.0.0.1:8000/rang/ | rang_list |
| http://127.0.0.1:8000/maxsulot/ | maxsulot_list |
| http://127.0.0.1:8000/shaxar/ | shaxar_list |
| http://127.0.0.1:8000/poyezd/ | poyezd_list |
| http://127.0.0.1:8000/admin/ | Admin panel |

## Admin

- **Login:** admin
- **Parol:** admin123

Modellar: Meva, Telefon, Komputer, SmartSoat (har birida 5 ta ma'lumot bor)
