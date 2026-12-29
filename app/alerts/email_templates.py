from app.alerts import mailer
from app.core import code_generator

from sqlalchemy.orm import Session

def send_verification_code_email(db: Session, email: str) -> None:
    code = code_generator.issue_code(db, email)
    minutes = int(code_generator.CODE_TTL.total_seconds() // 60)

    html_body = f"""
        <p>Poštovani,</p>
        <p>Vaš verifikacijski kod je: <strong>{code}</strong></p>
        <p>Ovaj kod vrijedi {minutes} minuta.</p>
        <p>Lijep pozdrav,<br>OsijekHousing tim</p>>
    """

    mailer.send_email(
        to_email=email,
        subject="Verifikacijski kod",
        body=html_body,
    )

