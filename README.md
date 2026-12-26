# Python basics

In this assignment, we will review programming concepts that we will use throughout this course. We will build an database of airports and search it using linear and binary search.


## Instructions
The lab repository comes with a single Python file named `airports.py`. Open it and complete the code to read a list of airport records from a file, then perform linear and binary searches over the data.

## Part 1: Populating the database

### Create the Airport class
- In airports.py, create an Airport class with attributes for `code`, `name`, `city`, `state`, `latitude`, and `longitude`.
    - `code`, `city`, `state`, and `name` will be string values
    - `latitude` and `longitude` will be floating-point values
    - Add a constructor (`__init__` method) to this class.
    - Add a `__repr__` method to this class which returns a string containing every Airport attribute (`__repr__` is a special Python function that is called whenever you print an object).

### Loading the data
We will use CSV files for many assignments in this class, including this one. Open the `airports.csv` file and look through the data to see what it contains. Each line contains a single airport record, with fields seperated by commas. Notice the first row is not an airport, it is called a "header row" and provides a name for each corresponding field. 

For example, the first few rows start with the following:

| code | icao | name | latitude | longitude | elevation | url | time\_zone | city\_code | country | city | state | county | type |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AAA | NTGA | Anaa | -17.3506654 | -145.51111994065877 | 36 |  | Pacific/Tahiti | AAA | PF |  |  |  | AP |
| AAB | YARY | Arrabury Airport | -26.6967835 | 141.049092 | 328 |  | Australia/Brisbane | AAB | AU | Tanbar | Queensland | Barcoo Shire | AP |
| AAC | HEAR | El Arish International Airport | 31.0742836 | 33.829171518733695 | 85 |  | Africa/Cairo | AAC | EG | Arish | Muhafazat Shamal Sina' |  | AP |
| AAD | HCAD | Adado Airport | 6.09628635 | 46.637708371259194 | 980 |  | Africa/Khartoum | AAD | SO | Adado |  |  | AP |
| AAE | DABB | Les Salines Airport | 36.821392 | 7.811857 | 36 |  | Africa/Algiers | AAE | DZ | El Hadjar | Annaba |  | AP |
| AAF | KAAF | Apalachicola Regional | 29.7302356 | -85.02964472072705 | 19 |  | America/New\_York | AAF | US | Apalachicola | Florida | Franklin County | AP |

Fortunately for us, Python provides a way to parse these files with the `csv` module. Consult the [Python documentation](https://docs.python.org/3/library/csv.html#csv.reader) for an example of how to use the csv module. For each line in the file, it will automatically split the fields into an array of strings. You can then access an individual field with standard array syntax (e.g., the `code` field is at index `[0]`, `icao` at index `[1]`, `name` at index `[2]`, and so on). 

### Implement `AirportDatabase.load_csv()`

- Read the given CSV file by opening the file, creating a `csv.reader()` over it, and processing each line in the file.
- For each line in the file, create an Airport object using your class and populate each attribute. The file contains fields which don't have an attribute in our Airport class. It's okay to ignore fields you don't care about.
- Once you have populated the Airport object for that row, append it to a list.
- After processing the entire file you should have a list of Airport objects.
- Return the list. Now your AirportDatabase should have a list of all airports, sorted by their airport code.


## Part 2: Searching the database

Since our airports are sorted in order of airport code, we can use binary search to efficiently query the database.

### Implement `find_by_code`

Since airports are listed in the CSV file sorted by airport code, we can use binary search to efficiently find an airport with a given code. The search should be case-insensitive (e.g., "pdx" and "PDX" should both return Portland International Airport). Return the matching Airport object if found, or None if an airport with that code does not exist in the database.


### Implement `find_by_state`

Find all airports with the given state using linear search. The search should be case-insensitive (e.g., "oregon" and "Oregon" should both return Portland International Airport, among others). Return *all* matching airports, or an empty list if an airport with that state does not exist in the database.

### Example output
```
$ python airports.py
Enter an aiport code: pdx
Airport(PDX, Portland International Airport, Portland, Oregon, 45.5875208, -122.593141)
Enter a state: oregon
AHM Sumner Parker Field
AST Astoria
BDY State
...
PDX Portland International Airport Oregon
PFC Pacific City State Oregon
PRZ Prineville Oregon
RBG Roseburg Municipal Airport
RDM Roberts Field Redmond Municipal Airport
SLE Mcnary Field
SUO Sun River
```

## Reflection
- What part of this lab did you find the easiest?
- What part was the hardest?
- What are some things you can do if you need extra help during this class?
- How many records are in the database?
- Compare the relative performance of binary search and linear search. Did anything surprise you, or not?
- Why couldn't we use binary search for looking up by state? If you wanted to 
  use binary search for this method, how would the underlying data need to change?


### Acknowledgements

Airport data comes from [https://github.com/lxndrblz/Airports](https://github.com/lxndrblz/Airports).
