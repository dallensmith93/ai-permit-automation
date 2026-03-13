"""Simple Flask UI for testing the permit automation workflow."""

from __future__ import annotations

import json

from flask import Flask, render_template, request

from workflows.permit_pipeline import run_pipeline

app = Flask(__name__)


def default_form_data() -> dict[str, str]:
    return {
        "project_address": "456 Solar Drive, Provo, Utah",
        "project_type": "Residential Solar Installation",
        "contractor_name": "SunVolt Energy",
        "license_number": "UT-44581",
        "installation_size_kw": "8.5",
        "property_owner": "Jamie Rivera",
        "valuation": "24000",
        "email": "permits@sunvolt.example",
        "phone": "801-555-0149",
    }


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    form_data = default_form_data()

    if request.method == "POST":
        form_data = {key: value for key, value in request.form.items()}
        result = run_pipeline(form_data)

    return render_template(
        "index.html",
        form_data=form_data,
        result=result,
        pretty_json=json.dumps(result, indent=2) if result else None,
    )


@app.route("/health", methods=["GET"])
def health():
    return {"status": "ok"}
