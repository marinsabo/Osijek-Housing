from pathlib import Path
import logging

from app.core import code_generator
from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
logger = logging.getLogger(__name__)


def _send_code_page(request: Request, email: str, flow: str, error_template: str = "landlord_signup.html"):
    try:
        from app.alerts import email_templates
    except (ImportError, KeyError):
        logger.exception("Email verification modules are not ready")
        return templates.TemplateResponse(
            request,
            error_template,
            {"error": "Email verification is not configured yet. Please try again later."},
            status_code=503,
        )

    try:
        email_templates.send_verification_code_email(email)
    except code_generator.TooManyRequests:
        return templates.TemplateResponse(
            request,
            error_template,
            {"error": "Too many codes have been requested. Please try again later."},
            status_code=429,
        )
    except Exception:
        logger.exception("Could not send landlord verification email")
        return templates.TemplateResponse(
            request,
            error_template,
            {"error": "We could not send the email. Check the mail configuration and try again."},
            status_code=503,
        )

    return templates.TemplateResponse(
        request,
        "enter_code.html",
        {"email": email.strip().lower(), "flow": flow},
    )

@router.get("/home")
def home(request: Request):
    return templates.TemplateResponse(request, "index.html")

@router.get("/login")
def login(request: Request):
    return templates.TemplateResponse(request, "login_options.html")

@router.get("/student-login")
def student_login(request: Request):
    return templates.TemplateResponse(request, "student_login.html")

@router.get("/landlord-login")
def landlord_login(request: Request):
    return templates.TemplateResponse(request, "landlord_login.html")

@router.get("/landlord-signup")
def landlord_signup(request: Request):
    return templates.TemplateResponse(request, "landlord_signup.html")

@router.post("/landlord-login")
async def landlord_email_login_submit(request: Request):
    form = await request.form()
    email = str(form.get("email", "")).strip()
    if not email:
        return templates.TemplateResponse(
            request,
            "landlord_login.html",
            {"error": "Enter your email address."},
            status_code=400,
        )
    return _send_code_page(request, email, "login", "landlord_login.html")

@router.post("/landlord-signup")
async def landlord_signup_submit(request: Request):
    form = await request.form()
    first_name = str(form.get("first_name", "")).strip()
    last_name = str(form.get("last_name", "")).strip()
    email = str(form.get("email", "")).strip()
    if not first_name or not last_name or not email:
        return templates.TemplateResponse(
            request,
            "landlord_signup.html",
            {"error": "Enter your first name, last name, and email address."},
            status_code=400,
        )
    return _send_code_page(request, email, "signup", "landlord_signup.html")

@router.post("/verify-code")
async def verify_landlord_code(request: Request):
    form = await request.form()
    email = str(form.get("email", "")).strip()
    submitted_code = str(form.get("code", "")).strip()
    flow = "signup" if form.get("flow") == "signup" else "login"

    try:
        from app.core import code_generator
    except (ImportError, KeyError):
        logger.exception("Verification-code module is not ready")
        return templates.TemplateResponse(
            request,
            "enter_code.html",
            {"email": email, "flow": flow,
             "error": "Email verification is not configured yet. Please try again later."},
            status_code=503,
        )

    valid = bool(email and submitted_code and code_generator.verify_code(email, submitted_code))
    return templates.TemplateResponse(
        request,
        "code_result.html",
        {
            "valid": valid,
            "email": email,
            "flow": flow,
            "message": (
                "Email address verified. Account creation still needs to be connected."
                if valid and flow == "signup" else
                "Email address verified. Login sessions still need to be connected."
                if valid else
                "That code is invalid, expired, or has used all allowed attempts."
            ),
        },
        status_code=200 if valid else 400,
    )

@router.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")
