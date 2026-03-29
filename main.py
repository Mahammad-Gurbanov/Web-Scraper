import requests
import selectorlib
import datetime, os
import sqlite3


# connect to db
connection = sqlite3.connect("temperatures_data.db")
cursor = connection.cursor()


if not os.path.exists("temperatures.txt"):
    with open("temperatures.txt", "w") as file_obj:
        file_obj.write("Date,Temp\n")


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


def store_data_in_txt(date: str,temp: str,file: str= "temperatures.txt") -> None:
    """
    Store both date and temperature in a txt file.
    :param date: The date of scrapping, as a string.
    :param temp: The temperature as a string.
    :param file: Where both date and temp, will be stored.
    By default, it's temperatures.txt
    :return: None
    """
    with open(file, "a") as file_obj:
        file_obj.write(date + "," + temp + "\n")


def store_data_in_db(date: str, time: str, temp: float) -> None:
    """
    Store date, time and temperature in a SQLite database file.
    :param date: String representation of date, in the format of dd:mm:yyyy.
    :param time: String representation of time, in the format of hh:mm:yyyy.
    :param temp: Float representation of temperature.
    :param file: path to sqlite database.
    :return: None
    """
    cursor.execute("INSERT INTO temperatures VALUES(?, ?, ?)",
                   (date, time, temp)
                   )
    connection.commit()


def get_avg_temperature() -> float:
    """
    Get the average temperature, from data stored in temperatures_data.db file.
    :return: Average temperature as a float, rounded to second decimal point.
    """
    cursor.execute("SELECT temperature from temperatures")
    temperatures = cursor.fetchall()
    print(temperatures)
    temp_sum = 0
    for col in temperatures:
        temp_sum += col[0]
    avg_temp = temp_sum / len(temperatures)
    return round(avg_temp, 2)


def get_temp_data(date: str) -> list[tuple]:
    """
    Get temp data from temperatures_data.db file, based on inputted date.
    :param date: String representation of date, in dd:mm:yyyy format.
    :return: List of tuples, each tuple representing a row in db.
    """
    cursor.execute("SELECT * FROM temperatures WHERE date=?", (date,))
    rows = cursor.fetchall()
    if not rows:
        raise ValueError("Please check the date")
    return rows


if __name__ == "__main__":
    print(get_temp_data('28:03:2026'))
