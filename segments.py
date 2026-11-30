MAX_SEGMENT_BYTES = 1024


def segment_name(number):
    return f"segment-{number:04d}.log"


def is_full(size):
    return size >= MAX_SEGMENT_BYTES
