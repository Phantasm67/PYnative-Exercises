def process_data(value):
    try:
        num = int(value)
    except ValueError as V:
        print(f"[log] process_data failed: {V}")
        raise

try:
    process_data("abc")
except ValueError as V:
    print(f"[main] Caught re-raised exception: {V}")