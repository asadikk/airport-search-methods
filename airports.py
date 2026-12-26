import pandas as pd


class Airport:
    def __init__(
        self,
        code: str,
        name: str,
        city: str,
        state: str,
        latitude: float,
        longitude: float,
    ) -> None:
        self.code = code
        self.name = name
        self.city = city
        self.state = state
        self.latitude = latitude
        self.longitude = longitude

    def __repr__(self) -> str:
        return f'{self.code}, {self.name}, {self.city}, {self.state}, {self.latitude}, {self.longitude}'


class AirportDatabase:
    def __init__(self, csv_path: str) -> None:
        self.airports = self._load(csv_path)

    def _load(self, csv_path: str):
        df = pd.read_csv(
            csv_path,
            dtype={
                'code': 'string',
                'name': 'string',
                'city': 'string',
                'state': 'string',
                'latitude': 'float',
                'longitude': 'float'
            }
        )

        airports = []
        for row in df.to_dict(orient='records'):
            airport = Airport(
                code=str(row['code']).strip(),
                name=str(row['name']).strip(),
                city=str(row['city']).strip(),
                state=str(row['state']).strip(),
                latitude=float(row['latitude']),
                longitude=float(row['longitude']),
            )
            airports.append(airport)

        return airports

    def find_by_code(self, code: str):
        left = 0
        right = len(self.airports) - 1

        while left <= right:
            mid = (left + right) // 2

            if self.airports[mid].code.upper() == code.upper():
                return self.airports[mid]
            if self.airports[mid].code.upper() < code.upper():
                left = mid + 1
            else:
                right = mid - 1

        return None
    

    def find_by_state(self, state: str):
        matches = []

        for airport in self.airports:
            if airport.state.upper() == state.upper():
                matches.append(airport)

        return matches


def main() -> None:
    db = AirportDatabase("airports.csv")

    code = input("Enter an aiport code: ")
    result = db.find_by_code(code)
    print(result)

    state = input("Enter a state: ")
    result = db.find_by_state(state)
    for airport in result:
        print(airport)


if __name__ == "__main__":
    main()
