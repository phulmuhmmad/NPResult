import requests
import urllib3
import csv
import time
import json

# Suppress SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def fetch_result(symbol):
    """Fetch result for a given symbol"""
    url = "https://results-api.ekantipur.com/search"
    data = {
        "symbol": symbol
    }
    
    headers = {
        "Accept": "*/*",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "Origin": "https://results.ekantipur.com",
        "Referer": "https://results.ekantipur.com/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36",
        "X-Requested-With": "XMLHttpRequest"
    }

    
    try:
        response = requests.post(url, data=data, headers=headers, verify=False)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"code": "ERROR", "message": f"Request failed: {e}", "data": None}
    except requests.exceptions.HTTPError as e:
        return {"code": "HTTP_ERROR", "message": f"HTTP error: {e}", "data": None}
    except json.JSONDecodeError:
        return {"code": "JSON_ERROR", "message": "Invalid JSON response", "data": None}

def display_see_result():
    # Read symbols, student name and DOB from CSV file
    symbols = []
    with open('symbole.csv', 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader, None)  # Skip header
        for row in reader:
            if len(row) >= 2:
                symbol_number = row[0].strip()
                student_name = row[1].strip()
                student_dob = ",".join(part.strip() for part in row[2:]).strip()

                if symbol_number.startswith('22'):
                    symbol = symbol_number[2:]
                else:
                    symbol = symbol_number

                symbols.append({
                    "Symbol": symbol,
                    "StudentName": student_name,
                    "InputDOB": student_dob
                })
    
    print(f"Found {len(symbols)} symbols to process")
    
    results = []
    
    # Process each symbol
    for i, row in enumerate(symbols, 1):
        symbol = row["Symbol"]
        print(f"Processing {i}/{len(symbols)}: {symbol}")
        
        result = fetch_result(symbol)
        
        # Extract data
        if result.get("code") == 200 and result.get("data"):
            data = result["data"]
            results.append({
                "Symbol": data.get("SYMBOL", ""),
                "StudentName": row["StudentName"],
                "InputDOB": row["InputDOB"],
                "DOB": data.get("DOB", ""),
                "GPA": data.get("GPA", ""),
                "Remark": data.get("REMARK", ""),
                "Status": "Success"
            })
        else:
            results.append({
                "Symbol": symbol,
                "StudentName": row["StudentName"],
                "InputDOB": row["InputDOB"],
                "DOB": "",
                "GPA": "",
                "Remark": "",
                "Status": f"Error: {result.get('message', 'Unknown error')}"
            })
        
        # Add a small delay to avoid overwhelming the server
        time.sleep(0.5)
    
    # Save results to CSV
    output_file = "see_results_output.csv"
    with open(output_file, 'w', newline='', encoding='utf-8') as file:
        fieldnames = ["Symbol", "StudentName", "InputDOB", "DOB", "GPA", "Remark", "Status"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
    
    print(f"\nResults saved to {output_file}")
    print(f"Total symbols processed: {len(symbols)}")
    print(f"Successful results: {len([r for r in results if r['Status'] == 'Success'])}")
    print(f"Failed results: {len([r for r in results if r['Status'] != 'Success'])}")
