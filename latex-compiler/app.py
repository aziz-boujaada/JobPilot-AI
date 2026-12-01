
from flask import Flask, request, send_file, jsonify
from werkzeug.utils import secure_filename
import subprocess
import tempfile
import shutil
import os
import io

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 256 * 1024


@app.get("/health")
def health():
    return jsonify({"status": "UP"})


@app.post("/compile")
def compile_latex():

    if "file" not in request.files:
        return jsonify({
            "error": "Missing LaTeX file"
        }), 400

    # Recuperer le nom dynamique du PDF
    filename = request.form.get(
        "filename",
        "CV_Candidate.pdf"
    )

    # Securiser le nom du fichier
    filename = secure_filename(filename)

    if not filename:
        filename = "CV_Candidate.pdf"

    if not filename.lower().endswith(".pdf"):
        filename += ".pdf"

    with tempfile.TemporaryDirectory() as workdir:

        tex_path = os.path.join(
            workdir,
            "main.tex"
        )

        request.files["file"].save(tex_path)

        # Photo optionnelle du candidat
        photo = "/assets/me.png"

        if os.path.exists(photo):
            shutil.copy(photo, workdir)

        try:

            result = subprocess.run(
                [
                    "pdflatex",
                    "-no-shell-escape",
                    "-interaction=nonstopmode",
                    "-halt-on-error",
                    "main.tex"
                ],
                cwd=workdir,
                env={
                    **os.environ,
                    "openin_any": "p",
                    "openout_any": "p"
                },
                capture_output=True,
                text=True,
                timeout=30
            )

            pdf_path = os.path.join(
                workdir,
                "main.pdf"
            )

            if (
                result.returncode != 0
                or not os.path.exists(pdf_path)
            ):
                return jsonify({
                    "error": "Compilation failed",
                    "details": result.stdout[-2000:]
                }), 422

            with open(pdf_path, "rb") as pdf:
                pdf_data = io.BytesIO(pdf.read())

            return send_file(
                pdf_data,
                mimetype="application/pdf",
                as_attachment=True,
                download_name=filename
            )

        except subprocess.TimeoutExpired:

            return jsonify({
                "error": "Compilation timeout"
            }), 408

