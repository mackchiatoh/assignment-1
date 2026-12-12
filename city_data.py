
class CityData:
    def __init__(self, name, start_year, data):
        self._name = name
        self._start_year = start_year
        self._data = data

    @property
    def name(self):
        return self._name

    @property
    def start_year(self):
        return self._start_year

    @property
    def end_year(self):
        return self._start_year + len(self._data) - 1

    def __getitem__(self, year):
        if not isinstance(year, int):
            raise TypeError("Year must be an integer")

        if year < self._start_year or year > self.end_year:
            raise IndexError("Year out of range")

        return self._data[year - self._start_year]

    @property
    def max_year(self):
        return self._start_year + self._data.index(max(self._data))

    @property
    def min_year(self):
        return self._start_year + self._data.index(min(self._data))

    def population_growth(self, start_year, end_year):
        return self[end_year] - self[start_year]
