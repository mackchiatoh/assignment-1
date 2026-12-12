
from csv import DictReader
from city_data import CityData


def read_city_from_csv(file_path, city_name):
    years = []
    populations = []

    with open(file_path, 'r', newline='') as csv_file:
        reader = DictReader(csv_file)

        for row in reader:
            if row['City'] == city_name:
                years.append(int(row['Year']))
                populations.append(int(row['Population']))

    if not years:
        raise ValueError(f"City not found: {city_name}")

    city_data = sorted(zip(years, populations))

    years = [item[0] for item in city_data]
    populations = [item[1] for item in city_data]

    return CityData(city_name, years[0], populations)
