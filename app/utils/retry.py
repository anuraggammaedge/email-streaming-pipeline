import time
import random
import smtplib
from functools import wraps
from app.utils.logger import get_logger

logger = get_logger("retry")

def retry(max_retries: int = 5, backoff_factor: int = 2, jitter: bool = True):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except smtplib.SMTPException as e:
                    if attempt == max_retries - 1:
                        logger.exception(f"All {max_retries} retry attempts failed")
                        raise

                    wait_time = backoff_factor**attempt

                    if jitter:
                        wait_time += random.uniform(0, 1)

                    logger.warning(
                        f"Attempt {attempt + 1} failed. "
                        f"Retrying in {wait_time:.2f}s. "
                        f"Error={e}"
                    )

                    time.sleep(wait_time)

        return wrapper

    return decorator