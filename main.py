import requests
import selectorlib
import datetime


def get_website(url: str) -> str:
    """
    Get websites html code as a string.

    @:param url: url of a website as a string.
    @:return: Return html code of website, as a string.

    """
    response = requests.get(url)
    return response.text


def get_temperature(html: str) -> str:
    """
    Get the temperature from a string of html code. The filtering details are in
    filter.yaml. If you want to apply a different filtering, change the contents
    of filter.yaml
    :param html: html code of website as a string.
    :return: The temperature as a string.
    """
    extractor = selectorlib.Extractor.from_yaml_file("filter.yaml")
    temp = extractor.extract(html)["temperature"]
    return temp


def get_date():
    """
    Get the current date. With the format of dd:mm:yyyy hh:mm:ss.
    :return: Current date as a string.
    """
    curr = datetime.datetime.now()
    return curr.strftime("%d:%m:%Y %H:%M:%S")


if __name__ == "__main__":
    url = "https://programmer100.pythonanywhere.com"
    website_data = get_website(url)
    temp = get_temperature(website_data)
    curr_date = get_date()
    print(website_data)
    print("Temperature is:", temp)
