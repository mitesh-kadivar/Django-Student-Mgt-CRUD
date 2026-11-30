
import logging
import time

logger = logging.getLogger("django.request")


class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        start_time = time.time()

        response = self.get_response(request)

        execution_time = time.time() - start_time

        user = (
            request.user.username
            if request.user.is_authenticated
            else "Anonymous"
        )

        logger.info(
            "User=%s | Method=%s | URL=%s | Status=%s | Time=%.4fs",
            user,
            request.method,
            request.path,
            response.status_code,
            execution_time
        )

        return response
