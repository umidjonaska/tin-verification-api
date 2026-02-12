import csv

def save_results_to_csv(results, output_file="inn_results.csv"):
    """
    Saves INN verification results to a CSV file.

    Args:
        results (list of dict): Each dictionary should have the following structure:
            {
                "inn": "1234567890",
                "company_name": "LLC Example",
                "status": "ACTIVE",
                "phones": "+7 495 123-45-67"
            }
        output_file (str): Name of the output CSV file.
    """
    fieldnames = ["INN", "Company Name", "Status", "Phones"]

    with open(output_file, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for item in results:
            writer.writerow({
                "INN": item.get("inn", ""),
                "Company Name": item.get("company_name", ""),
                "Status": item.get("status", ""),
                "Phones": item.get("phones", "")
            })

    print(f"Results have been saved to '{output_file}' successfully")
