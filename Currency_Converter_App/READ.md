# 💱 Real-Time Currency Converter (Python)

## 🎯 Project Overview

A simple, command-line Python application designed to fetch real-time exchange rates from an external API and perform currency conversions based on user input.

## 🛠️ Technologies Used

* **Python 3.x**
* **Requests:** Used for making HTTP GET requests to the `exchangerate-api.com` service to retrieve the latest currency rates.
* **JSON:** Used for handling and parsing the API response data.

## ✨ Key Features and Applied Skills

1.  **API Consumption:** Successfully integrates with an external web service to handle dynamic data retrieval.
2.  **Error Handling:** Implements `try-except` blocks to gracefully manage potential issues such as network errors or invalid API responses.
3.  **Clean Code Structure:** Organizes logic into dedicated functions (`get_exchange_rates`, `convert_currency`, `main`) for high readability and modularity.
4.  **Interactive Interface:** Provides a simple, numerical menu for the user to select the target currency (TRY, USD, EUR, GBP) and input the amount for conversion.

## 🚀 Setup and Running the Application

### 1. Install Dependencies

Install the necessary Python library:

```bash
pip install -r requirements.txt