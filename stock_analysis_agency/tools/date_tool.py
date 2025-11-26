import datetime

def get_current_date() -> str:
    """
    Returns the current date in ISO format (YYYY-MM-DD).

    Returns:
        str: The current date.
    """
    print(f"Today is: {datetime.date.today().isoformat()}")
    return datetime.date.today().isoformat()