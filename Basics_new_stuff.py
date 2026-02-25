positions = [
    {'id':1,
    "position":"Duomenu analitikas",
     "location":"vilnius",
     "salary":1850,
     "recuired_skils":"SQL, excel, windows, powerbi, python"},
    {'id':2,
     "position": "Frontend programuotojas",
     "location": "kaunas",
     "salary": 2200,
     "recuired_skils": "HTML, CSS, JavaScript, React, Git"},
    {'id':3,
     "position": "Sistemų administratorius",
     "location": "klaipeda",
     "salary": 2000,
     "recuired_skils": "Linux, Windows Server, Networking, Docker, Bash"}
]
id_counter = 3

while True:
    print("-------------------------")
    print("1. Parinkti pozicija.")
    print("2. Įtraukti pozicija.")
    print("3. Redaguoti pozicija.")
    print("4. Trinti pozicija.")
    print("5. Išeiti iš programos.")
    print("-------------------------")
    choise = input()
    match choise:
        case '1':
            print("Atvaizduoju pozicijas")
            for pozicija in pozicijos:
                print(f"{positions['id']}. {positions['title']}  location: {dish['origin']}  salary: €{positions['price']:.2f}  Recuired_skills:"
                       f" {positions['recuired_skils']}")
        case '2':
            print("Įtraukiu pozicija:")
            print("Įveskite pozicija:")
            position = input()
            print("Įveskite darbo lokacija:")
            country = input()
            print("Įveskite atlyginima:")
            salary = float(input())
            print("Įveskite recuired_skills:")
            recuired_skills = input()
            id_counter += 1
            position = {
                'id': id_counter,
                "position": position,
                "location": location,
                "salary": salary,
                "recuired_skills": recuired_skills
            }
            positions.append(position)
        case '3':
            print("Redaguoju pozicija")
            print('Įrašykite id pozicijos kuria norite redaguoti')
            edit_id = int(input())
            for position in positions:
                if position['id'] == edit_id:
                    print("Įveskite pavadinimą:")
                    position['position'] = input()
                    print("Įveskite darbo lokacija:")
                    dish['location'] = input()
                    print("Įveskite atlyginima:")
                    dish['salary'] = float(input())
                    print("Įveskite recuired_skills:")
                    dish['recuired_skills'] = input()
        case '4':
            print("Trinu pozicija:")
            print('Įrašykite id pozicijos kuria norite trinti')
            del_id  = int(input())
            for position in positions:
                if position['id'] == del_id:
                    position.remove(position)
                    print("Pozicija sėkmingai ištrinta")
                    break
        case '5':
            print("Išeiti iš programos")
            break
        case _:
            print("Netinkamas pasirinkimas, bandykite iš naujo.")