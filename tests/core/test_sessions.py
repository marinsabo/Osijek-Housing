from app.core.models import UserSession, User
from datetime import datetime, timedelta, timezone
from sqlalchemy import delete, select

def test_deleting_user_deletes_session(session, user):
    user_session = UserSession(user_id=user.id, token_hash="a" * 64,
                               expires_at=datetime.now(timezone.utc) + timedelta(days=30))
    session.add(user_session)
    session.commit()
    session.refresh(user_session)

    session_id = user_session.id

    session.execute(delete(User).where(User.id == user.id))
    session_result = session.execute(select(UserSession).where(UserSession.id == session_id))
    found_session = session_result.scalar_one_or_none()

    assert found_session is None