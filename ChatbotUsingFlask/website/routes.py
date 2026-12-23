import os
from uuid import uuid4

from flask import Blueprint, current_app, redirect, render_template, request, session, url_for
from openai import OpenAI

from . import db
from .models import Message

routes = Blueprint("routes", __name__)

MAX_CONTEXT_MESSAGES = 20
ERROR_REPLY = "Sorry, I'm having trouble connecting to the AI service."


def conversation_id():
    """Give each browser its own conversation, kept in the signed session cookie."""
    if "conversation_id" not in session:
        session["conversation_id"] = uuid4().hex
    return session["conversation_id"]


def history():
    return Message.query.filter_by(conversation_id=conversation_id()).order_by(Message.id).all()


def ask(question, previous):
    """Send the question with recent messages for context. Returns None if the call fails."""
    messages = [
        {"role": "user" if m.messagetype == "sent" else "assistant", "content": m.message}
        for m in previous[-MAX_CONTEXT_MESSAGES:]
    ]
    messages.append({"role": "user", "content": question})
    try:
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        response = client.chat.completions.create(model="gpt-5-mini", messages=messages)
        return response.choices[0].message.content.strip()
    except Exception:
        current_app.logger.exception("OpenAI request failed")
        return None


@routes.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        return render_template("history.html", results=history())

    query = request.args.get("query", "").strip()
    if not query:
        return render_template("response_view.html", results=history())

    answer = ask(query, history())
    if answer is None:
        return render_template("response_view.html", results=history(), error=ERROR_REPLY)

    chat = conversation_id()
    db.session.add(Message(conversation_id=chat, messagetype="sent", message=query))
    db.session.add(Message(conversation_id=chat, messagetype="received", message=answer))
    db.session.commit()
    # Redirect so that refreshing the page does not ask the same question again.
    return redirect(url_for("routes.home"))
