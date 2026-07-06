from PIL import Image, ImageDraw, ImageFont

# Create canvas
width, height = 1000, 650
image = Image.new("RGB", (width, height), "#F4F6F9")
draw = ImageDraw.Draw(image)

# Colors
header_color = "#1E3A5F"
text_color = "#222222"
accent_color = "#2E8B57"

# Load fonts
title_font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 40)
heading_font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 24)
text_font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 22)

# Header
draw.rectangle((0, 0, width, 100), fill=header_color)
draw.text((30, 25), "NGO PROFILE BOARD", fill="white", font=title_font)

# Information
name = "Muhammad Sarfraz"
occupation = "Chairman, Saiban Kisan Society (NGO)"
phone = "0300-6148327"
employees = 25        # Change this value as needed

# Content
y = 150

draw.text((50, y), "Name:", fill=accent_color, font=heading_font)
draw.text((250, y), name, fill=text_color, font=text_font)

y += 60
draw.text((50, y), "Occupation:", fill=accent_color, font=heading_font)
draw.text((250, y), occupation, fill=text_color, font=text_font)

y += 60
draw.text((50, y), "Phone Number:", fill=accent_color, font=heading_font)
draw.text((250, y), phone, fill=text_color, font=text_font)

y += 60
draw.text((50, y), "Total Employees:", fill=accent_color, font=heading_font)
draw.text((250, y), str(employees), fill=text_color, font=text_font)

y += 100
draw.text((50, y), "About the Organization:", fill=accent_color, font=heading_font)

description = (
    "Saiban Kisan Society is a non-governmental organization "
    "working for the welfare of farmers through training, "
    "community development, agricultural awareness, and support programs."
)

draw.multiline_text(
    (50, y + 40),
    description,
    fill=text_color,
    font=text_font,
    spacing=8
)

# Save image
image.save("Muhammad_Sarfraz_Board.png")

print("Chart board created successfully!")
