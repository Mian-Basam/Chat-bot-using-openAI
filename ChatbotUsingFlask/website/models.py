from datetime import datetime, timezone

from . import db


class Message(db.Model):
    """One chat message. conversation_id keeps each browser's history separate."""

    id = db.Column(db.Integer, primary_key=True)
    conversation_id = db.Column(db.String(32), nullable=False, index=True)
    messagetype = db.Column(db.String(10), nullable=False)  # "sent" or "received"
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))

    @property
    def timestamp(self):
        return self.created_at.strftime("%d %b %Y, %H:%M UTC")
