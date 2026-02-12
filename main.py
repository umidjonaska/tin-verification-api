import requests
from inn import prepare_inn_list, raw_inn_text
from save_to_csv import save_results_to_csv

API_KEY = "YOUR_API_KEY"
API_URL = "https://suggestions.dadata.ru/suggestions/api/4_1/rs/suggest/party"

# Prepare the list of INNs from raw input
inn_list = prepare_inn_list(raw_inn_text)
total_inn = len(inn_list)

headers = {
    "Authorization": f"Token {API_KEY}",
    "Content-Type": "application/json"
}

results = []

for idx, inn in enumerate(inn_list, start=1):
    try:
        data = {"query": inn}
        response = requests.post(API_URL, json=data, headers=headers).json()

        if response['suggestions']:
            info = response['suggestions'][0]['data']
            status = info['state']['status']
            company_name = info['name']['full_with_opf']
            phones = ", ".join([p['number'] for p in info.get('phones', [])]) if info.get('phones') else ""
        else:
            status = "NOT_FOUND"
            company_name = ""
            phones = ""
    except Exception as e:
        # If an error occurs, return empty result with ERROR status
        status = "ERROR"
        company_name = ""
        phones = ""

    results.append({
        "inn": inn,
        "company_name": company_name,
        "status": status,
        "phones": phones
    })

    # Display progress in the console
    print(f"Processed {idx}/{total_inn} INNs...", end="\r")

# Save results to CSV file
save_results_to_csv(results)

print(f"\nAll {total_inn} INNs have been processed successfully")
