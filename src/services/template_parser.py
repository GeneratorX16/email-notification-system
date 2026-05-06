from typing import Any

def template_parser(content: str, variables: dict[str, Any]) -> str:
    """
    Generates the textual content and replaces the placeholders with the variables available.

    Parameters
    ----------
    content : str
        The content to generate the text on. Variables are given enclosed in "{}". To escape, double ({{ or }})
    variables : dict[str, Any]
        A key value pair of variables
    Returns
    -------
    str
        The final text after replacing the placeholders with their values
    """
    
    return content.format(**variables)


def variable_validator(variables: dict[str, Any]):
    for key, value in variables:
        key_type = type(key)
        value_type = type(value)

        if key_type != str:
            raise ValueError(f"Can only accept strings as keys! Received {key_type}")
        
        if value_type != str:
            raise ValueError(f"Can only accept strings as values! Received type {value_type} for key {key_type}")


if __name__ == "__main__":
    print(template_parser("Hi, {username}", {"username": "James"}))