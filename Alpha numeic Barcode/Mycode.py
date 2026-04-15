# python program to generate a Barcode(to store Alpha-numeric data)
import barcode
from barcode import Code128

# Make sure to pass the number as string
data1 = 'IN-2022-09-22'

# Create Obect of Code128; Pass data as it's parameter
my_code = Code128(data1)

# Save your Barcode using .save method
my_code.save("Mybarcode")