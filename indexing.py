# indexing
# accessing element using [start:end:stop]
# ending index is exclusive


credit_number="1234-5678-1236"
print(credit_number[0])
print(credit_number[0:4])
# starting index is inclusive
print(credit_number[5:9])
# if we need everyting till end
print(credit_number[5:])
# for negative indexing starts from other side like we get 6 for -1
print(credit_number[-1])

print(credit_number[::3])

# get last four digits
last_digits=credit_number[-4:]
print(f"XXXX:XXXX:{last_digits}")


# reverse credit_numbers
credit_number=credit_number[::-1]
print(credit_number)