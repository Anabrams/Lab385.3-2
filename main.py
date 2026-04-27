import csv
file_path= 'data/country.csv'

with open(file_path, encoding='utf8') as f:
    csv_reader = csv.reader(f,delimiter=',')
    for line in csv_reader:
        print(line)

# basic printing of all rows/records
    for line in csv_reader:
        print(line)
for line_no, line in enumerate(csv_reader, 1):
    if line_no == 1:
        print("header:")
        print(line)
        print('Data:')
    else:
        print(line)

#opening csv as a dictionary
with open(file_path, encoding='utf8') as f:
    csv_reader = csv.DictReader(f)

    next(csv.reader)

    for dict in csv_reader:
        print(f'The area of {dict['name']} is {dict['area']} km2')
        print(dict)

#opening as dict but with customer field names
field_names = ['country Name', 'area', 'code2', 'code3']

with open(file_path, encoding='utf8') as f:
    csv_reader = csv.DictReader(f, field_names)

    for dict in csv_reader:
        print(dict)
