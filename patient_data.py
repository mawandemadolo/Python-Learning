import json

file_path = "attachments/patient_records.txt"
result_dict = {}

with (open(file_path, 'r') as raw_data):
    patient_records = raw_data.read().strip().splitlines()


def is_type_dict():
    """
    This function checks if the input data is a dictionary.
    """
    if type(patient_records) is not dict:
        print("\nThe input file content is not in dictionary format.")
    print()


def convert_to_json():
    """
    This function converts the data from input file into a JSON format.
    """
    for item in patient_records:
        each_record = item.split(',')
        patient_name = each_record[0]
        result_dict[patient_name] = {}

        record_length = range(1, len(each_record), 2)
        for data in record_length:
            service_name = each_record[data]
            service_cost = float(each_record[data + 1])
            result_dict[patient_name][service_name] = service_cost
    print("Converted data in JSON format:\n", json.dumps(result_dict, indent=4))
    print()


def costs_incurred():
    """
    This function calculates the total cost incurred by each patient.
    It is parsed as input in function write_output_files().
    """
    output = ""
    for item in patient_records:
        each_record = item.split(',')
        patient_name = each_record[0]
        patient_bill = 0.0

        record_length = range(1, len(each_record), 2)
        for data in record_length:
            service_cost = float(each_record[data + 1])
            patient_bill += service_cost
        output += f"Patient: {patient_name}\n"
        output += f"Total Bill: ${patient_bill:.2f}\n\n"
    return output


def write_output_file():
    """
    This function takes output from another function called costs_incurred().
    It uses it as input, then prints the output to the patient_bills.txt file.
    """
    with open("attachments/patient_bills.txt", "w") as txt_file:
        total_bill = costs_incurred()
        txt_file.write(total_bill)


def patient_avg_cost():
    """
    This function calculates the average cost for each patient.
    """
    for item in patient_records:
        each_record = item.split(',')
        patient_name = each_record[0]
        patient_bill = 0.0
        avg_cost = 0.0
        count = 0

        record_length = range(1, len(each_record), 2)
        for data in record_length:
            service_cost = float(each_record[data + 1])
            patient_bill += service_cost
            count += 1
            avg_cost = patient_bill / count
        print(f"Average cost for {patient_name}: ${avg_cost:.2f}")
    print()


def uncovered_fees():
    """
    This function calculates the uncovered fees for each patient.
    """
    for item in patient_records:
        each_record = item.split(',')
        patient_name = each_record[0]
        patient_bill = 0.0
        own_pocket_pay = 0.0

        record_length = range(1, len(each_record), 2)
        for data in record_length:
            service_cost = float(each_record[data + 1])
            patient_bill += service_cost

            if patient_bill < 400:
                own_pocket_pay = float(patient_bill * 30 / 100)
            else:
                own_pocket_pay = float(patient_bill * 40 / 100)

        print(f"Uncovered fees for {patient_name}: ${own_pocket_pay:.2f}")


if __name__ == "__main__":
    """
    This is the main function that calls the other functions.
    """
    is_type_dict()
    convert_to_json()
    costs_incurred()
    write_output_file()
    patient_avg_cost()
    uncovered_fees()





