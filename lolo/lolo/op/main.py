def check_for_negr(person: str):
    if person == "negr":
        return "negr"
    raise ValueError("not negr")


print(check_for_negr("white"))
