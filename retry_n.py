import random
from functools import wraps
from typing import Callable, Any


def retry(n: int) -> Callable:
    def retry_inner(f: Callable) -> Callable:
        @wraps(f)
        def wrapper(*args: Any, **kwds: Any) -> Any:
            val = None
            for _ in range(n):
                val = f(*args, **kwds)
                if val:
                    break
            return val
        return wrapper
    return retry_inner


@retry(5)
def return_three() -> Any:
    number = random.randint(0, 5)
    print(number)
    if number == 3:
        return number
    return None


if __name__ == "__main__":
    return_three()
