import os
from flask import (Blueprint, current_app, render_template, request, redirect, url_for,
                   send_file, flash, jsonify)
from werkzeug.utils import secure_filename
from . import db
from .models import Dataset
from .utils import (load_csv, preview_dataframe, summary_statistics,
                    missing_analysis, correlation_matrix, compute_kpis,
                    dataframe_to_csv_bytes)
import pandas as pd
import io


bp = Blueprint("main", __name__)


def allowed_file(filename):
    return filename.lower().endswith(".csv")


@bp.route("/")
def index():
    datasets = Dataset.query.order_by(Dataset.uploaded_at.desc()).all()
    return render_template("index.html", datasets=datasets)


@bp.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if not file or file.filename == "":
        flash("No file selected", "warning")
        return redirect(url_for("main.index"))
    if not allowed_file(file.filename):
        flash("Only CSV files are allowed", "danger")
        return redirect(url_for("main.index"))

    filename = secure_filename(file.filename)
    save_name = f"{int(pd.Timestamp.now().timestamp())}_{filename}"
    path = os.path.join(current_app.config["UPLOAD_FOLDER"], save_name)
    file.save(path)

    ds = Dataset(filename=save_name, original_name=filename)
    db.session.add(ds)
    db.session.commit()

    return redirect(url_for("main.dataset_view", dataset_id=ds.id))


@bp.route("/dataset/<int:dataset_id>")
def dataset_view(dataset_id):
    ds = Dataset.query.get_or_404(dataset_id)
    path = os.path.join(current_app.config["UPLOAD_FOLDER"], ds.filename)
    df = load_csv(path)
    preview = preview_dataframe(df)
    stats = summary_statistics(df)
    missing = missing_analysis(df)
    corr = correlation_matrix(df)
    kpis = compute_kpis(df)
    return render_template("dataset.html", dataset=ds, preview=preview, stats=stats,
                           missing=missing, corr=corr, kpis=kpis)


@bp.route("/dataset/<int:dataset_id>/export")
def dataset_export(dataset_id):
    ds = Dataset.query.get_or_404(dataset_id)
    path = os.path.join(current_app.config["UPLOAD_FOLDER"], ds.filename)
    df = load_csv(path)
    csv_bytes = dataframe_to_csv_bytes(df)
    return send_file(io.BytesIO(csv_bytes), mimetype="text/csv",
                     as_attachment=True, download_name=ds.original_name)


@bp.route("/api/dataset/<int:dataset_id>/corr")
def api_corr(dataset_id):
    ds = Dataset.query.get_or_404(dataset_id)
    path = os.path.join(current_app.config["UPLOAD_FOLDER"], ds.filename)
    df = load_csv(path)
    corr = correlation_matrix(df)
    return jsonify(corr)
