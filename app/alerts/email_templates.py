from app.alerts import code_generator, mailer

def send_verification_code_email(email: str) -> None:
    code = code_generator.issue_code(email)
    minutes = int(code_generator.CODE_TTL.total_seconds() // 60)

    html_body = f"""
        <p>Poštovani,</p>
        <p>Vaš verifikacijski kod je: <strong>{code}</strong></p>
        <p>Ovaj kod vrijedi {minutes} minuta.</p>
        <p>Lijep pozdrav,<br>OsijekHousing tim</p>
    """

    mailer.send_email(
        to_email=email,
        subject="Verifikacijski kod",
        body=html_body,
    )

