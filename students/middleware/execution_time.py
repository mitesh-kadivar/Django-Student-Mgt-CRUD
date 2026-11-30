
import time
import logging

logger = logging.getLogger(__name__)


class ExecutionTimeMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        start = time.perf_counter()

        response = self.get_response(request)

        total_time = time.perf_counter() - start

        response["X-Execution-Time"] = f"{total_time:.4f}s"

        if total_time > 0.1:
            logger.warning(
                "Slow request: %s took %.4f seconds",
                request.path,
                total_time
            )

        return response
