from open_channel.core.hydraulics import ChannelInput

class ValidationError(Exception):
    pass

def validate_inputs(discharge_str: str, width_str: str, slope_str: str, mannings_str: str) -> ChannelInput:
    try:
        q = float(discharge_str)
    except ValueError:
        raise ValidationError("Discharge (Q) must be a valid number.")

    try:
        b = float(width_str)
    except ValueError:
        raise ValidationError("Channel width (b) must be a valid number.")

    try:
        s = float(slope_str)
    except ValueError:
        raise ValidationError("Bed slope (S) must be a valid number.")

    try:
        n = float(mannings_str)
    except ValueError:
        raise ValidationError("Manning coefficient (n) must be a valid number.")

    if q <= 0:
        raise ValidationError("Discharge (Q) must be greater than zero.")
    if b <= 0:
        raise ValidationError("Channel width (b) must be greater than zero.")
    if s <= 0:
        raise ValidationError("Bed slope (S) must be greater than zero.")
    if n <= 0:
        raise ValidationError("Manning coefficient (n) must be greater than zero.")

    return ChannelInput(discharge=q, width=b, slope=s, mannings_n=n)
