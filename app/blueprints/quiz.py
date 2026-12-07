from flask import Blueprint, render_template, request
from ..data_loader import get_quiz, compute_quiz_result
quiz_bp = Blueprint("quiz", __name__, url_prefix="/quiz")
@quiz_bp.route("/", methods=["GET","POST"])
def index():
    quiz = get_quiz()
    if request.method == "POST":
        answers = {}
        for q in quiz["preguntas"]:
            raw = request.form.get(q["id"])
            if raw is not None and raw.isdigit():
                answers[q["id"]] = int(raw)
        if len(answers) < len(quiz["preguntas"]):
            return render_template("quiz/index.html", quiz=quiz, error="Responde todas las preguntas.")
        result = compute_quiz_result(answers)
        return render_template("quiz/result.html", quiz=quiz, result=result)
    return render_template("quiz/index.html", quiz=quiz, error=None)
