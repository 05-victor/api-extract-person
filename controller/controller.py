from flask import Blueprint, request

from service.service import service_extract


api = Blueprint('api', __name__)


@api.route("/extract", methods=["POST"])
def extract():
    return service_extract(request.files)


