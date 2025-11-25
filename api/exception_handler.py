from rest_framework.views import exception_handler
from rest_framework.response import Response
from .utils import api_response


def custom_exception_handler(exc, context):
    # DRF default exception handling
    response = exception_handler(exc, context)

    if response is not None:
        response.data = api_response(
            success=False,
            message=getattr(exc, "detail", str(exc)),
            data=None,
            status_code=response.status_code,
        )
    else:
        # Unexpected server error
        response = Response(
            api_response(
                success=False,
                message="Internal server error",
                data=None,
                status_code=500,
            ),
            status=500,
        )
    return response
