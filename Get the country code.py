countrycode={'India':'0091', 'Saudi':'0966', }
print("Country code for india is")
print(countrycode.get('India', 'Not Found'))

print("Country code for Saudi is")
print(countrycode.get('Saudi', 'Not Found'))

print("Country code for USA is")
print(countrycode.get('USA', 'Not Found'))