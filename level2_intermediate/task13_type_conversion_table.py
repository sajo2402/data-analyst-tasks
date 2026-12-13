"""Display safe type conversions for several Python values."""
values = [42, 3.99, '100', '7.5', True, 0]
for value in values:
    # int('7.5') is impossible, so only use int() where it can succeed.
    int_value = "Error"
    float_value = "Error"
    try:
        int_value = int(value)
    except (ValueError, TypeError):
        int_value = "impossible"
    try:
        float_value = float(value)
    except (ValueError, TypeError):
        float_value = "impossible"
    print(f"value={value!r} type={type(value).__name__} int={int_value} float={float_value} str={str(value)!r} bool={bool(value)}")
