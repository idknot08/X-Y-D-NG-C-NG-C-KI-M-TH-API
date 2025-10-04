# import pyfiglet
# def logo():
#     T = "API"
#     ASCII_art_1 = pyfiglet.figlet_format(T,font='slant')
#     print(ASCII_art_1)


import art

# Tạo ra ASCII Art cho từ "Hello"
def logo():
    ascii_art = art.text2art("    API   ")
    print(ascii_art)


