import csv

# Дані для запису у CSV-файл
data = [
    ['gender', 'Name', 'Age', 'has_children','City'],
    ['male','John', 30, 'yes','New York'],
    ['female','Alice', 25, 'no','Los Angeles'],
    ['male','Bob', 35, 'no','Chicago']
]

# Відкриття CSV-файлу для запису
with open('output.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(data)

with open('output.csv', newline='') as csvfile:
    reader = list(csv.reader(csvfile))


list_csv = []

for row in reader[1:]:
    list_csv.append(dict(zip(reader[0], row)))



list_comp_csv = [dict(zip(reader[0], row)) for row in reader[1:]]

print(list_csv)

for row in list_comp_csv:
    if row['Name'] == 'John':
        print(f'Name: {row.get('Name')}, Age: {row.get('Age')}, City: {row.get('City')}')


