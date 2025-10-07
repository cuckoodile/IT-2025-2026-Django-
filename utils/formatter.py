def format(text:str):
    # Docstring (Documented String)
    """
    Returns the passed string arguement as title cased and cleared from white spaces.
    """

    return " ".join(text.title().split())