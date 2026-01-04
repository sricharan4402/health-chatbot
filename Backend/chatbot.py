import csv

def load_diseases():
    diseases = []
    with open("disease_data.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            diseases.append(row)
    return diseases


# Load once
diseases = load_diseases()


def get_response(user_msg):
    user_msg = user_msg.lower()

    for disease in diseases:
        symptom_list = disease["symptoms"].lower().split(",")

        match_count = 0
        for symptom in symptom_list:
            if symptom.strip() in user_msg:
                match_count += 1

        if match_count >= 1:
            return (
                f"Possible disease: {disease['disease']}\n"
                f"Advice: {disease['advice']}"
            )

    return "No matching disease found. Please consult a doctor."
