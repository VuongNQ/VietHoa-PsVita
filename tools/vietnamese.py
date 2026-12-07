"""Bộ ký tự tiếng Việt dùng chung cho các công cụ."""

LOWER = (
    "àáảãạăằắẳẵặâầấẩẫậ"
    "èéẻẽẹêềếểễệ"
    "ìíỉĩị"
    "òóỏõọôồốổỗộơờớởỡợ"
    "ùúủũụưừứửữự"
    "ỳýỷỹỵ"
    "đ"
)
UPPER = LOWER.upper()

# Ký tự có dấu (không gồm ASCII)
VIETNAMESE_EXTRA = LOWER + UPPER

# Bộ đầy đủ một font tiếng Việt cần có: ASCII in được + ký tự có dấu
ASCII_PRINTABLE = "".join(chr(c) for c in range(0x20, 0x7F))
VIETNAMESE_FULL = ASCII_PRINTABLE + VIETNAMESE_EXTRA

assert len(LOWER) == 67 and len(UPPER) == 67 and len(set(VIETNAMESE_EXTRA)) == 134
