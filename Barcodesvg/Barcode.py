import barcode
from barcode import EAN13

# EAN13 based Barcode can store 13 numbers
data = '4527811595962'

# Create Object of EAN13; Pass data as it's parameter
my_code = EAN13(data)

# Save my Barcode using .save method
my_code.save("Barcode") 