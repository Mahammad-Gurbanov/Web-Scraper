import requests


def get_website(url: str) -> str:
    """
    Get websites html code as a string.

    @:param url: url of a website as a string.
    @:return: Return html code of website, as a string.

    """
    response = requests.get(url)
    return response.text


if __name__ == "__main__":
    url = "https://programmer100.pythonanywhere.com"
    website_data = get_website(url)
    print(website_data)