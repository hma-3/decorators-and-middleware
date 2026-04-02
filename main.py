import time
from functools import wraps


def print_task_header(task_number, title: str) -> None:
    """Print a clear section header for each task."""
    print(f"\nTask {task_number}. {title}")
    print("-" * 60)


# --- Task 1: Function that returns a function ---

def outer():
    def inner():
        print("Hello from inner")

    return inner


# --- Task 2: Manual function wrapping ---

def greet(name):
    return f"Hello, {name}"


def wrapper(func):
    def inner(name):
        print("Before function call")
        result = func(name)
        print("After function call")
        return result

    return inner


# --- Task 3: Logging decorator ---

def logger(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result

    return inner


# --- Task 4: Timer decorator ---

def timer(func):
    @wraps(func)
    def inner(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        print(f"Execution time: {end_time - start_time:.6f} seconds")
        return result

    return inner


# --- Task 5: Positive argument check decorator ---

def positive_only(func):
    @wraps(func)
    def inner(*args, **kwargs):
        numeric_values = []
        numeric_values.extend(value for value in args if isinstance(value, (int, float)))
        numeric_values.extend(value for value in kwargs.values() if isinstance(value, (int, float)))

        if any(value <= 0 for value in numeric_values):
            return "Error: all numeric arguments must be positive"

        return func(*args, **kwargs)

    return inner


# --- Task 6: Decorator for *args and **kwargs ---

def debug_args(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print(f"Positional args: {args}")
        print(f"Keyword args: {kwargs}")
        return func(*args, **kwargs)

    return inner


# --- Task 8: Parameterized repeat decorator ---

def repeat(n):
    def decorator(func):
        @wraps(func)
        def inner(*args, **kwargs):
            result = None
            for _ in range(n):
                result = func(*args, **kwargs)
            return result

        return inner

    return decorator


# --- Task 9: Parameterized logger decorator ---

def log_with_prefix(prefix):
    def decorator(func):
        @wraps(func)
        def inner(*args, **kwargs):
            print(f"[{prefix}] Calling: {func.__name__}")
            result = func(*args, **kwargs)
            print(f"[{prefix}] Result: {result}")
            return result

        return inner

    return decorator


# --- Task 10: Simple middleware wrapper ---

def middleware(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print("Before request")
        result = func(*args, **kwargs)
        print("After request")
        return result

    return inner


# --- Task 11: Authorization middleware ---

def require_auth(func):
    @wraps(func)
    def inner(user, *args, **kwargs):
        if not user.get("authenticated", False):
            return "Access denied"
        return func(user, *args, **kwargs)

    return inner


# --- Task 12: Error handling middleware ---

def handle_errors(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as error:
            return f"Friendly error: {error}"

    return inner


# --- Task 15: Rate limiting decorator ---

def limit_calls(n):
    def decorator(func):
        call_counter = 0

        @wraps(func)
        def inner(*args, **kwargs):
            nonlocal call_counter
            if call_counter >= n:
                return "Call limit exceeded"
            call_counter += 1
            return func(*args, **kwargs)

        return inner

    return decorator


# --- Task 16: Simple cache decorator ---

def simple_cache(func):
    cache = {}

    @wraps(func)
    def inner(*args, **kwargs):
        cache_key = (args, tuple(sorted(kwargs.items())))
        if cache_key in cache:
            return cache[cache_key]

        result = func(*args, **kwargs)
        cache[cache_key] = result
        return result

    return inner


# --- Task 18: Pure behavior transformation decorator ---

def to_uppercase_result(func):
    @wraps(func)
    def inner(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, str):
            return result.upper()
        return result

    return inner


# --- Task 19: Compose decorators ---

def compose_decorators(d1, d2):
    def composed_decorator(func):
        return d1(d2(func))

    return composed_decorator


def main() -> None:
    # Task 1
    print_task_header(1, "Function that returns a function")
    returned_function = outer()
    print("Stored function object:", returned_function)
    returned_function()
    print("Explanation: a function is a value in Python, so it can be returned and stored.")
    print("This is higher-order behavior because outer works with another function.")

    # Task 2
    print_task_header(2, "Manual wrapping of a function")
    wrapped_greet = wrapper(greet)
    print("Wrapped greet result:", wrapped_greet("Maria"))
    print("Explanation: wrapper adds behavior before and after greet execution.")
    print("The original function logic stays same, but call flow becomes extended.")

    # Task 3
    print_task_header(3, "Logging decorator")

    @logger
    def square(x):
        return x * x

    @logger
    def add_numbers(a, b):
        return a + b

    @logger
    def join_words(first, second):
        return f"{first} {second}"

    square(5)
    add_numbers(7, 8)
    join_words("clean", "code")

    # Task 4
    print_task_header(4, "Timer decorator")

    @timer
    def slow_sum(n):
        total = 0
        for number in range(n):
            total += number
        return total

    print("slow_sum(10_000):", slow_sum(10_000))
    print("slow_sum(200_000):", slow_sum(200_000))

    # Task 5
    print_task_header(5, "Decorator that allows only positive numbers")

    @positive_only
    def multiply(a, b):
        return a * b

    print("multiply(2, 3):", multiply(2, 3))
    print("multiply(-2, 3):", multiply(-2, 3))
    print("Explanation: decorator validates inputs before original function runs.")

    # Task 6
    print_task_header(6, "Decorator for *args and **kwargs")

    @debug_args
    def no_arguments():
        return "No args here"

    @debug_args
    def sum_three(a, b, c):
        return a + b + c

    @debug_args
    def greet_with_prefix(name, prefix="Hello"):
        return f"{prefix}, {name}"

    print("no_arguments():", no_arguments())
    print("sum_three(1, 2, 3):", sum_three(1, 2, 3))
    print("greet_with_prefix(name='Anna', prefix='Hi'):", greet_with_prefix(name="Anna", prefix="Hi"))

    # Task 7
    print_task_header(7, "Decorator metadata and functools.wraps")

    def basic_decorator_without_wraps(func):
        def inner(*args, **kwargs):
            return func(*args, **kwargs)

        return inner

    def basic_decorator_with_wraps(func):
        @wraps(func)
        def inner(*args, **kwargs):
            return func(*args, **kwargs)

        return inner

    @basic_decorator_without_wraps
    def sample_without_wraps():
        return "demo"

    @basic_decorator_with_wraps
    def sample_with_wraps():
        return "demo"

    print("Name without wraps:", sample_without_wraps.__name__)
    print("Name with wraps:", sample_with_wraps.__name__)
    print("wraps keeps original metadata (__name__, docstring, etc.).")

    # Task 8
    print_task_header(8, "Parameterized repeat decorator")

    @repeat(3)
    def say_hi():
        print("Hi")

    say_hi()
    print("Explanation: we need one extra nesting level to accept n first.")

    # Task 9
    print_task_header(9, "Parameterized logger with prefixes")

    @log_with_prefix("INFO")
    def run_info_task():
        return "Done info"

    @log_with_prefix("WARNING")
    def run_warning_task():
        return "Done warning"

    @log_with_prefix("ERROR")
    def run_error_task():
        return "Done error"

    run_info_task()
    run_warning_task()
    run_error_task()

    # Task 10
    print_task_header(10, "Simple middleware wrapper")

    def handle_request_simple():
        return "OK"

    wrapped_request_handler = middleware(handle_request_simple)
    print("Response:", wrapped_request_handler())
    print("This is middleware behavior because logic is added around request handling.")

    # Task 11
    print_task_header(11, "Authorization middleware")

    @require_auth
    def dashboard(user):
        return f"Welcome, {user['name']}"

    authenticated_user = {"name": "Olena", "authenticated": True}
    unauthenticated_user = {"name": "Taras", "authenticated": False}

    print("Authenticated user:", dashboard(authenticated_user))
    print("Unauthenticated user:", dashboard(unauthenticated_user))

    # Task 12
    print_task_header(12, "Error handling middleware")

    def divide(a, b):
        return a / b

    safe_divide = handle_errors(divide)
    print("divide(10, 2):", safe_divide(10, 2))
    print("divide(10, 0):", safe_divide(10, 0))

    # Task 13
    print_task_header(13, "Combining decorators")

    @logger
    @timer
    @positive_only
    def process_data(x):
        return x * 2

    print("process_data(5):", process_data(5))
    print("process_data(-5):", process_data(-5))
    print("Order: logger -> timer -> positive_only -> original function")

    # Task 14
    print_task_header(14, "Manual middleware chain building")

    def log_request(func):
        @wraps(func)
        def inner(user):
            print(f"Request from user: {user.get('name', 'Unknown')}")
            return func(user)

        return inner

    def authorize(func):
        @wraps(func)
        def inner(user):
            if not user.get("authenticated", False):
                return "Access denied in chain"
            return func(user)

        return inner

    def handle_request_chain(user):
        if user.get("raise_error"):
            raise RuntimeError("Chain runtime issue")
        return f"Request handled for {user['name']}"

    middleware_chain = handle_errors(log_request(authorize(handle_request_chain)))
    print("Chain (auth user):", middleware_chain({"name": "Ira", "authenticated": True}))
    print("Chain (no auth):", middleware_chain({"name": "Max", "authenticated": False}))
    print("Chain (error):", middleware_chain({"name": "Nadiia", "authenticated": True, "raise_error": True}))

    # Task 15
    print_task_header(15, "Rate limiting with closure")

    @limit_calls(3)
    def ping():
        return "pong"

    print("Call 1:", ping())
    print("Call 2:", ping())
    print("Call 3:", ping())
    print("Call 4:", ping())
    print("Counter is stored in closure variable call_counter.")

    # Task 16
    print_task_header(16, "Caching results")

    @simple_cache
    def square_cached(x):
        print("Calculating...")
        return x * x

    print("square_cached(5):", square_cached(5))
    print("square_cached(5):", square_cached(5))
    print("square_cached(8):", square_cached(8))

    # Task 17
    print_task_header(17, "Data validation middleware")

    def validate_name(func):
        @wraps(func)
        def inner(data):
            name = data.get("name")
            if name is None or str(name).strip() == "":
                return "Validation error: 'name' is required"
            return func(data)

        return inner

    @validate_name
    def create_user(data):
        return f"User {data['name']} created"

    print("Valid data:", create_user({"name": "Yulia"}))
    print("Missing key:", create_user({}))
    print("Empty name:", create_user({"name": "   "}))

    # Task 18
    print_task_header(18, "Decorator as pure behavior transformation")

    @to_uppercase_result
    def greet_user(name):
        return f"Hello, {name}"

    @to_uppercase_result
    def return_number():
        return 42

    print("greet_user('Andrii'):", greet_user("Andrii"))
    print("return_number():", return_number())
    print("Decorator transforms function output without changing source function body.")

    # Task 19
    print_task_header(19, "Compose for decorators")

    def add_stars(func):
        @wraps(func)
        def inner(*args, **kwargs):
            return f"*** {func(*args, **kwargs)} ***"

        return inner

    def add_exclamation(func):
        @wraps(func)
        def inner(*args, **kwargs):
            return f"{func(*args, **kwargs)}!"

        return inner

    @compose_decorators(add_stars, add_exclamation)
    def say_clean_code():
        return "clean code"

    print("Composed decorators result:", say_clean_code())

    # Task 20
    print_task_header(20, "Functional Request Processing Engine")

    def validate_positive(func):
        @wraps(func)
        def inner(user, value):
            if value <= 0:
                return "Validation error: value must be positive"
            return func(user, value)

        return inner

    @handle_errors
    @timer
    @logger
    @require_auth
    @validate_positive
    def handle_request_engine(user, value):
        # Simulate an internal runtime error for one test scenario.
        if value == 13:
            raise ValueError("Unlucky value caused internal error")
        return f"Processed value: {value}"

    user_ok = {"name": "Sofiia", "authenticated": True}
    user_no_auth = {"name": "Petro", "authenticated": False}

    print("Scenario 1 (authorized + valid):", handle_request_engine(user_ok, 7))
    print("Scenario 2 (not authorized):", handle_request_engine(user_no_auth, 7))
    print("Scenario 3 (negative value):", handle_request_engine(user_ok, -5))
    print("Scenario 4 (internal error):", handle_request_engine(user_ok, 13))


if __name__ == "__main__":
    main()
