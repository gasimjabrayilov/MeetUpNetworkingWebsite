from __future__ import annotations

import logging
import os
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

try:
    from dotenv import load_dotenv  # type: ignore
except Exception:  # pragma: no cover
    load_dotenv = None  # type: ignore[assignment]

if load_dotenv is not None:
    load_dotenv()

logger = logging.getLogger("uvicorn.error")

try:
    from supabase import Client, create_client  # type: ignore
except Exception:  # pragma: no cover
    Client = Any  # type: ignore[misc,assignment]
    create_client = None  # type: ignore[assignment]

app = FastAPI(title="MeetUp Network")

APP_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=str(APP_DIR / "static")), name="static")

templates = Jinja2Templates(directory=str(APP_DIR / "templates"))

SUPPORTED_LANGS = ("en", "az", "ru")

TEXTS: dict[str, dict[str, Any]] = {
    "en": {
        "brand": "MeetUp Network",
        "nav": {"home": "Home", "about": "About", "services": "Services", "contact": "Contact"},
        "hero": {
            "title": "Connect. Grow. Scale Your Business",
            "subtitle": "We bring business owners together to create opportunities, partnerships, and growth.",
            "primary": "Join the Network",
            "secondary": "Contact Us",
        },
        "benefits": {
            "title": "Why Join Our Network?",
            "items": [
                "Strong business connections",
                "New opportunities",
                "Knowledge sharing",
                "Growth-focused environment",
            ],
        },
        "services_preview": {
            "title": "Business Solutions for Members",
            "text": "We also help our members grow with digital solutions including data analysis, AI automation, and website development.",
            "button": "Explore Services",
        },
        "cta": {"title": "Ready to Grow Your Business?", "button": "Contact Us"},
        "about": {
            "title": "About Our Network",
            "text": "Our networking club connects entrepreneurs, business owners, and professionals to share ideas, build partnerships, and grow together. We focus on creating a strong and supportive business environment.",
            "cards": [
                {"title": "Trust", "text": "Clear communication and a supportive environment."},
                {"title": "Connections", "text": "Meaningful relationships that lead to growth."},
                {"title": "Progress", "text": "Practical actions and modern tools for members."},
            ],
        },
        "services": {
            "title": "Our Services",
            "intro": "We help businesses improve performance using modern digital tools.",
            "items": [
                {
                    "title": "Data Analysis",
                    "text": "Understand your business data and make better decisions.",
                },
                {
                    "title": "AI Automation",
                    "text": "Automate repetitive tasks and improve efficiency.",
                },
                {
                    "title": "Website Development",
                    "text": "Build modern websites to attract clients.",
                },
                {
                    "title": "Business Analysis",
                    "text": "Identify problems and improve your business processes.",
                },
            ],
            "cta": "Get Free Consultation",
        },
        "join": {
            "title": "Join the Network",
            "subtitle": "Join our WhatsApp group to connect with members and stay updated.",
            "button": "Open WhatsApp Group",
        },
        "contact": {
            "title": "Contact Us",
            "subtitle": "Send us a message and we’ll get back to you soon.",
            "name": "Name",
            "contact": "Phone number",
            "message": "Message",
            "send": "Send Message",
            "sent": "Thanks! Your message has been sent.",
        },
        "lang_label": "Language",
    },
    "az": {
        "brand": "MeetUp Network",
        "nav": {"home": "Ana səhifə", "about": "Haqqımızda", "services": "Xidmətlər", "contact": "Əlaqə"},
        "hero": {
            "title": "Əlaqə qurun. İnkişaf edin. Biznesinizi böyüdün",
            "subtitle": "Biz biznes sahiblərini imkanlar, tərəfdaşlıqlar və inkişaf üçün bir araya gətiririk.",
            "primary": "Şəbəkəyə qoşulun",
            "secondary": "Bizimlə əlaqə",
        },
        "benefits": {
            "title": "Niyə şəbəkəmizə qoşulmalısınız?",
            "items": [
                "Güclü biznes əlaqələri",
                "Yeni imkanlar",
                "Bilik mübadiləsi",
                "İnkişafa yönəlmiş mühit",
            ],
        },
        "services_preview": {
            "title": "Üzvlər üçün biznes həlləri",
            "text": "Biz həmçinin üzvlərimizin məlumat analizi, AI avtomatlaşdırması və vebsayt hazırlanması daxil olmaqla rəqəmsal həllərlə böyüməsinə kömək edirik.",
            "button": "Xidmətlərə baxın",
        },
        "cta": {"title": "Biznesinizi böyütməyə hazırsınız?", "button": "Bizimlə əlaqə"},
        "about": {
            "title": "Şəbəkəmiz haqqında",
            "text": "Bizim şəbəkə klubumuz sahibkarları, biznes sahiblərini və peşəkarları ideyaları bölüşmək, tərəfdaşlıqlar qurmaq və birlikdə inkişaf etmək üçün bir araya gətirir. Biz güclü və dəstəkləyici biznes mühiti yaratmağa fokuslanırıq.",
            "cards": [
                {"title": "Etibar", "text": "Aydın ünsiyyət və dəstəkləyici mühit."},
                {"title": "Əlaqələr", "text": "İnkişafa aparan mənalı əlaqələr."},
                {"title": "İrəliləyiş", "text": "Üzvlər üçün praktik addımlar və müasir alətlər."},
            ],
        },
        "services": {
            "title": "Xidmətlərimiz",
            "intro": "Biz müasir rəqəmsal alətlərdən istifadə edərək bizneslərin performansını yaxşılaşdırmağa kömək edirik.",
            "items": [
                {
                    "title": "Məlumat analizi",
                    "text": "Biznes məlumatlarınızı anlayın və daha doğru qərarlar verin.",
                },
                {
                    "title": "AI avtomatlaşdırması",
                    "text": "Təkrarlanan işləri avtomatlaşdırın və səmərəliliyi artırın.",
                },
                {
                    "title": "Vebsayt hazırlanması",
                    "text": "Müştəri cəlb edən müasir vebsaytlar qurun.",
                },
                {
                    "title": "Biznes analizi",
                    "text": "Problemləri müəyyən edin və biznes proseslərinizi yaxşılaşdırın.",
                },
            ],
            "cta": "Pulsuz konsultasiya alın",
        },
        "join": {
            "title": "Şəbəkəyə qoşulun",
            "subtitle": "Üzvlərlə əlaqə qurmaq və yeniliklərdən xəbərdar olmaq üçün WhatsApp qrupumuza qoşulun.",
            "button": "WhatsApp qrupunu açın",
        },
        "contact": {
            "title": "Əlaqə",
            "subtitle": "Mesaj göndərin, tezliklə sizə geri dönüş edəcəyik.",
            "name": "Ad",
            "contact": "Telefon nömrəsi",
            "message": "Mesaj",
            "send": "Mesaj göndər",
            "sent": "Təşəkkürlər! Mesajınız göndərildi.",
        },
        "lang_label": "Dil",
    },
    "ru": {
        "brand": "MeetUp Network",
        "nav": {"home": "Главная", "about": "О нас", "services": "Услуги", "contact": "Контакт"},
        "hero": {
            "title": "Общайтесь. Растите. Масштабируйте бизнес",
            "subtitle": "Мы объединяем владельцев бизнеса, чтобы создавать возможности, партнёрства и рост.",
            "primary": "Вступить в сеть",
            "secondary": "Связаться",
        },
        "benefits": {
            "title": "Почему стоит присоединиться?",
            "items": [
                "Надёжные деловые связи",
                "Новые возможности",
                "Обмен знаниями",
                "Среда, ориентированная на рост",
            ],
        },
        "services_preview": {
            "title": "Решения для участников",
            "text": "Мы также помогаем участникам расти с помощью цифровых решений: аналитики данных, AI‑автоматизации и разработки сайтов.",
            "button": "Посмотреть услуги",
        },
        "cta": {"title": "Готовы развивать бизнес?", "button": "Связаться"},
        "about": {
            "title": "О нашей сети",
            "text": "Наш клуб нетворкинга объединяет предпринимателей, владельцев бизнеса и профессионалов, чтобы делиться идеями, строить партнёрства и расти вместе. Мы фокусируемся на создании сильной и поддерживающей деловой среды.",
            "cards": [
                {"title": "Доверие", "text": "Понятная коммуникация и поддерживающая среда."},
                {"title": "Связи", "text": "Значимые отношения, которые приводят к росту."},
                {"title": "Прогресс", "text": "Практичные шаги и современные инструменты для участников."},
            ],
        },
        "services": {
            "title": "Наши услуги",
            "intro": "Мы помогаем бизнесу повышать эффективность с помощью современных цифровых инструментов.",
            "items": [
                {
                    "title": "Аналитика данных",
                    "text": "Понимайте данные вашего бизнеса и принимайте более взвешенные решения.",
                },
                {
                    "title": "AI‑автоматизация",
                    "text": "Автоматизируйте рутинные задачи и повышайте эффективность.",
                },
                {
                    "title": "Разработка сайтов",
                    "text": "Создавайте современные сайты, которые привлекают клиентов.",
                },
                {
                    "title": "Бизнес‑анализ",
                    "text": "Находите проблемы и улучшайте бизнес‑процессы.",
                },
            ],
            "cta": "Получить бесплатную консультацию",
        },
        "join": {
            "title": "Вступить в сеть",
            "subtitle": "Присоединяйтесь к нашей группе WhatsApp, чтобы общаться с участниками и получать обновления.",
            "button": "Открыть группу WhatsApp",
        },
        "contact": {
            "title": "Связаться с нами",
            "subtitle": "Напишите нам — мы ответим в ближайшее время.",
            "name": "Имя",
            "contact": "Номер телефона",
            "message": "Сообщение",
            "send": "Отправить",
            "sent": "Спасибо! Ваше сообщение отправлено.",
        },
        "lang_label": "Язык",
    },
}

_supabase_client: Client | None = None


def get_supabase() -> Client | None:
    global _supabase_client
    if _supabase_client is not None:
        return _supabase_client

    supabase_url = os.getenv("SUPABASE_URL", "").strip()
    supabase_key = (
        os.getenv("SUPABASE_SERVICE_ROLE_KEY", "").strip()
        or os.getenv("SUPABASE_ANON_KEY", "").strip()
        or os.getenv("SUPABASE_KEY", "").strip()
    )

    if not supabase_url or not supabase_key:
        return None

    if create_client is None:
        logger.warning("Supabase client library is not available; skipping DB insert. Install with `pip install -r requirements.txt`.")
        return None

    _supabase_client = create_client(supabase_url, supabase_key)
    return _supabase_client


def supabase_table_name() -> str:
    return (os.getenv("SUPABASE_TABLE") or "clients").strip() or "clients"


def get_lang(request: Request) -> str:
    lang = (request.query_params.get("lang") or "en").lower()
    return lang if lang in SUPPORTED_LANGS else "en"


def base_context(*, request: Request, lang: str, page: str) -> dict[str, Any]:
    return {
        "request": request,
        "lang": lang,
        "t": TEXTS[lang],
        "page": page,
        "whatsapp_join_url": "https://chat.whatsapp.com/L62IkC8eP0f5mJ4aMszcrf?mode=gi_t",
        "supported_langs": [
            {"code": "en", "label": "EN"},
            {"code": "az", "label": "AZ"},
            {"code": "ru", "label": "RU"},
        ],
    }


@app.get("/", response_class=HTMLResponse, name="home")
def home(request: Request) -> HTMLResponse:
    lang = get_lang(request)
    return templates.TemplateResponse("home.html", base_context(request=request, lang=lang, page="home"))


@app.get("/about", response_class=HTMLResponse, name="about")
def about(request: Request) -> HTMLResponse:
    lang = get_lang(request)
    return templates.TemplateResponse("about.html", base_context(request=request, lang=lang, page="about"))


@app.get("/services", response_class=HTMLResponse, name="services")
def services(request: Request) -> HTMLResponse:
    lang = get_lang(request)
    return templates.TemplateResponse(
        "services.html", base_context(request=request, lang=lang, page="services")
    )


@app.get("/join", response_class=HTMLResponse, name="join")
def join(request: Request) -> HTMLResponse:
    lang = get_lang(request)
    return templates.TemplateResponse("join.html", base_context(request=request, lang=lang, page="join"))


@app.get("/contact", response_class=HTMLResponse, name="contact")
def contact(request: Request) -> HTMLResponse:
    lang = get_lang(request)
    sent = request.query_params.get("sent") == "1"
    ctx = base_context(request=request, lang=lang, page="contact")
    ctx["sent"] = sent
    return templates.TemplateResponse("contact.html", ctx)


@app.post("/contact", name="contact_submit")
async def contact_submit(
    request: Request,
    name: str = Form(...),
    contact: str = Form(...),
    message: str = Form(...),
) -> RedirectResponse:
    lang = get_lang(request)
    name = name.strip()
    contact = contact.strip()
    message = message.strip()

    logger.info("Contact form submitted: name=%s contact=%s message_len=%s", name, contact, len(message))
    print({"ad": name, "contact": contact, "message": message})

    sb = get_supabase()
    if sb is None:
        logger.info(
            "Supabase not configured; skipping DB insert. Set SUPABASE_URL + SUPABASE_SERVICE_ROLE_KEY (or SUPABASE_ANON_KEY)."
        )
    else:
        try:
            resp = sb.table(supabase_table_name()).insert(
                {"ad": name, "contact": contact, "message": message}
            ).execute()
            logger.info("Supabase insert OK: table=%s", supabase_table_name())
            print({"supabase": "ok", "table": supabase_table_name(), "data": getattr(resp, "data", None)})
        except Exception:
            logger.exception("Failed to insert contact form data into Supabase.")
            print({"supabase": "error", "table": supabase_table_name()})

    redirect_url = f"{request.url_for('contact')}?lang={lang}&sent=1"
    return RedirectResponse(url=redirect_url, status_code=303)
