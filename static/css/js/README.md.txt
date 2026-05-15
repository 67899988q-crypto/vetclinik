# ВетДруг — сайт ветеринарной клиники

Учебный проект, выполнен в рамках производственной (эксплуатационной) практики.  
Студентка: Цицера Тамара Владимировна  
Университет: МУ им. С.Ю. Витте

## Стек технологий
- Python 3.11
- Django 5.0
- SQLite 3
- HTML5 / CSS3 / JavaScript
- Git / GitHub

## Установка и запуск
```bash
git clone https://github.com/67899988q-crypto/vetclinic.git
cd vetclinic
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py runserver