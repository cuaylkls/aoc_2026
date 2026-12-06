def open_wrapper(day_no: int, use_test: bool = False, **kwargs):
    file = f"data/day{day_no}{'_test' if use_test else ''}.txt"

    return open(file, **kwargs)