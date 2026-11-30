def is_valid_email(email):
    if not isinstance(email, str):
        return False

    if not email or len(email) > 254:
        return False

    if email.count("@") != 1:
        return False

    local_part, domain = email.split("@")

    return (
        is_valid_local_part(local_part)
        and is_valid_domain(domain)
    )


def is_valid_local_part(local_part):
    if not local_part or len(local_part) > 64:
        return False

    if local_part.startswith(".") or local_part.endswith("."):
        return False

    if ".." in local_part:
        return False

    allowed_chars = (
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "0123456789"
        ".!#$%&'*+/=?^_`{|}~-"
    )

    for char in local_part:
        if char not in allowed_chars:
            return False

    return True


def is_valid_domain(domain):
    if not domain:
        return False

    domain_parts = domain.split(".")

    if len(domain_parts) < 2:
        return False

    for part in domain_parts:
        if not is_valid_domain_part(part):
            return False

    top_level_domain = domain_parts[-1]

    if len(top_level_domain) < 2:
        return False

    if not top_level_domain.isascii():
        return False

    if not top_level_domain.isalpha():
        return False

    return True


def is_valid_domain_part(part):
    if not part or len(part) > 63:
        return False

    if part.startswith("-") or part.endswith("-"):
        return False

    for char in part:
        if not (char.isascii() and (char.isalnum() or char == "-")):
            return False

    return True