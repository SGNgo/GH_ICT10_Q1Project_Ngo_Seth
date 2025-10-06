# Data type in Python
from pyscript import display

# DIV 1 (INTRODUCTION)
introduction = 'Heat Check! Welcome to our store!'
x = 'Seth'
y = 'Ngo'
brands = ['Adidas', 'Nike', 'New Balance', 'On Cloud', 'Crocs']

# DIV 2 (AVAILABLE SIZES)
adidas_sizes = "OG Sambas - 5-13 MEN AND WOMEN"
nike_sizes = "Jordan 1 Travis Scott - 11-12 MENS"
new_balance_sizes = "New Balance 9060 - 8-10 MENS"
on_cloud_sizes = "On Cloud Black/Ivory - 7-12 MENS"
crocs_sizes = "Lightning McQueen Crocs - 5-15 MENS"

# DIV 3 (SHOE ITEMS & PRICES)
adidas_price = "OG Sambas - 2,500 Pesos"
nike_price = "Jordan 1 Travis Scott - 7,500 Pesos"
new_balance_price = "New Balance 9060 - 2,000 Pesos"
on_cloud_price = "On Cloud Black/Ivory - 5,000 Pesos"
crocs_price = "Lightning McQueen Crocs - 1,500 Pesos"

# DIV 1 INTRO
display(introduction, target='div1')
display(f'Owner is {x} {y}', target='div1')
display(f'We include brands like {", ".join(brands)}', target='div1')

# DIV 2 SIZES
display(adidas_sizes, target='div2')
display(nike_sizes, target='div2')
display(new_balance_sizes, target='div2')
display(on_cloud_sizes, target='div2')
display(crocs_sizes, target='div2')

# DIV 3 PRICES
display(adidas_price, target='div3')
display(nike_price, target='div3')
display(new_balance_price, target='div3')
display(on_cloud_price, target='div3')
display(crocs_price, target='div3')
