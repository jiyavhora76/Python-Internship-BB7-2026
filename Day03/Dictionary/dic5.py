default_settings = {
    "theme": "light",
    "language": "English",
    "notifications": True,
    "font_size": 12
}

user_settings = {
    "theme": "dark",
    "font_size": 16
}

final_settings = {**default_settings, **user_settings}

print(final_settings)