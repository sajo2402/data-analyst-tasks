"""Display safe type conversions for several Python values."""
values = [42, 3.99, '100', '7.5', True, 0]
for value in values:
    # A decimal string cannot be passed directly to int(); avoid that invalid conversion.
    int_value = "not applicable" if isinstance(value, str) and "." in value else int(value)
    float_value = float(value)
    print(f"value={value!r} type={type(value).__name__} int={int_value} float={float_value:g} str={str(value)!r} bool={bool(value)}")

# int('7.5') and int('3.99') are invalid conversions; convert through float first.
