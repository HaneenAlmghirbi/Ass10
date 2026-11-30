
def is_valid_email(email):
    if not isinstance(email, str):
        return False

    if not email or len(email) > 254:
        return False

    if email.count("@") != 1:
        return False

    local_part, domain = email.split("@")

    if not local_part or not domain:
        return False

    if "." not in domain:
        return False

    if " " in email:
        return False

    return True