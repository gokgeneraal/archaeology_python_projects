#number of sites input
while True:
    try:
        number_of_sites = int(input("How many sites have you excavated?: "))
        if number_of_sites <= 0:
            print("Enter a positive number.")
            continue
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    else:
        break

#empty dict for the nested loop
data_dictionary = {}

#nested loop appending all info to the dictionary
while number_of_sites > 0:
    site_name = input("What is the name of the site?: ").strip().capitalize()
    while True:
        try:
            num_of_artifacts = int(input(f"How many artifacts did you find at {site_name}?: "))
            if num_of_artifacts < 0:
                print("Enter 0 or a positive number.")
                continue
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        else:
            break
    list_of_artifacts = []
    number_of_sites -= 1

    while num_of_artifacts > 0:
        artifact_name = input("What is the name of the artifact?: ")
        list_of_artifacts.append(artifact_name)
        num_of_artifacts -= 1

    data_dictionary[site_name] = list_of_artifacts

#def fuction for printing the summary
def summary(data_dictionary):
    for site_name, list_of_artifacts in data_dictionary.items():
        count = len(data_dictionary[site_name])
        print(f"{site_name}: {count} artifacts → {list_of_artifacts}")


print("----------SUMMARY---------")
summary(data_dictionary)











