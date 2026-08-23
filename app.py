from flask import Flask, request, render_template, send_file
import os

from contract_reader import read_contract
from ai_review import review_contract
from report import create_report


app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

UPLOAD = "uploads"
REPORT = "reports"

ALLOWED_EXTENSIONS = {"docx"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".",1)[1].lower()
        in ALLOWED_EXTENSIONS
    )
os.makedirs(UPLOAD, exist_ok=True)
os.makedirs(REPORT, exist_ok=True)


@app.route("/")
def index():
    return render_template(
        "index.html"
    )


@app.route(
    "/review",
    methods=["POST"]
)
def review():

    if "file" not in request.files:
        return "没有上传文件"


    file = request.files["file"]

    if not allowed_file(file.filename):
        return "只支持docx文件"

    if file.filename == "":
        return "文件名为空"

    path = os.path.join(
        UPLOAD,
        file.filename
    )


    file.save(path)


    # 读取合同
    contract = read_contract(path)


    # AI审查
    result = review_contract(
        contract
    )


    # 生成报告
    report_path = os.path.join(
        REPORT,
        "合同AI审查报告.docx"
    )


    create_report(
        result,
        report_path
    )


    return render_template(
        "index.html",
        result=result
    )


@app.route("/download")
def download():

    return send_file(
        "reports/合同AI审查报告.docx",
        as_attachment=True
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
