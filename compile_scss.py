import sass

css = sass.compile(
    filename="static/scss/style.scss",
    output_style="expanded"
)

with open("static/css/style.css", "w", encoding="utf-8") as f:
    f.write(css)

print("SCSS compiled successfully!")