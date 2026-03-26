print("Welcome to SA Province Explorer.")

# list information
provinces = {
    "gauteng": {
        "name": "Gauteng",
        "capital": "Johannesburg",
        "population": 16100000,
        "area": 18178,
        "languages": "Zulu, English, Afrikaans"
    },
    "western cape": {
        "name": "Western Cape",
        "capital": "Cape Town",
        "population": 7000000,
        "area": 129462,
        "languages": "Afrikaans, English, Xhosa"
    },
    "kwazulu-natal": {
        "name": "KwaZulu-Natal",
        "capital": "Pietermaritzburg",
        "population": 11500000,
        "area": 94361,
        "languages": "Zulu, English"
    },
    "eastern cape": {
        "name": "Eastern Cape",
        "capital": "Bhisho",
        "population": 6700000,
        "area": 168966,
        "languages": "Xhosa, Afrikaans, English"
    },
    "free state": {
        "name": "Free State",
        "capital": "Bloemfontein",
        "population": 2900000,
        "area": 129825,
        "languages": "Sesotho, Afrikaans"
    },
    "limpopo": {
        "name": "Limpopo",
        "capital": "Polokwane",
        "population": 5900000,
        "area": 125754,
        "languages": "Sepedi, Tsonga, Venda"
    },
    "mpumalanga": {
        "name": "Mpumalanga",
        "capital": "Mbombela",
        "population": 4700000,
        "area": 76495,
        "languages": "Swazi, Zulu, Ndebele"
    },
    "north west": {
        "name": "North West",
        "capital": "Mahikeng",
        "population": 4100000,
        "area": 104882,
        "languages": "Setswana, Afrikaans"
    },
    "northern cape": {
        "name": "Northern Cape",
        "capital": "Kimberley",
        "population": 1300000,
        "area": 372889,
        "languages": "Afrikaans, Setswana"
    }
}

# Welcome + list provinces
print("\nWelcome to the South African Province Explorer!\n")
print("Here are the 9 provinces:")
for p in provinces.values():
    print("-", p["name"])

# Loop for repeated exploration
while True:
    # FIX: strip + lower for safe matching
    user_input = input("\nEnter a province name: ").strip().lower()

    if user_input in provinces:
        province = provinces[user_input]

        print(f"\n--- {province['name']} ---")
        print(f"{'Capital City:':<20} {province['capital']}")
        print(f"{'Population:':<20} {province['population']:,}")
        print(f"{'Area (km²):':<20} {province['area']:,}")
        print(f"{'Languages:':<20} {province['languages']}")
    else:
        print("Province not found. Please try again.")

    # Continue?
    again = input("\nWould you like to explore another province? (yes/no): ").strip().lower()
    if again != "yes":
        print("Goodbye!")
        break