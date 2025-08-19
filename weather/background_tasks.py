import json
import re
import threading

import requests

from ai_driven_outfit_planner_for_any_weather.api_keys import WEATHER_API_KEY, WEATHER_ENDPOINT, GOOGLE_API_KEY
import google.generativeai as genai


def fetch_weather_data(weather_data_instance):
    city = weather_data_instance.city
    forecast = "current"
    if weather_data_instance.forecast_type == "Future":
        url = f"{WEATHER_ENDPOINT}forecast.json?key={WEATHER_API_KEY}&q={city}&days=4&aqi=no&alerts=n"
    else:
        url = f'{WEATHER_ENDPOINT}{forecast}.json?key={WEATHER_API_KEY}&q={city}&aqi=no'
    try:
        response = requests.get(url)
        response.raise_for_status()
        if response.status_code == 200:
            data = response.json()
            filtered_data = {
                "temp_c": data["current"]["temp_c"],
                "temp_f": data["current"]["temp_f"],
                "condition": data["current"]["condition"]
            }
            data["current"] = filtered_data
            forecast_filtered_data = []
            if 'forecast' in data and 'forecastday' in data['forecast']:
                for day in data['forecast']['forecastday']:
                    forecast_filtered_data.append({
                        "date": day["date"],
                        "day": {
                            "maxtemp_c": day["day"]["maxtemp_c"],
                            "maxtemp_f": day["day"]["maxtemp_f"],
                            "mintemp_c": day["day"]["mintemp_c"],
                            "mintemp_f": day["day"]["mintemp_f"],
                            "avgtemp_c": day["day"]["avgtemp_c"],
                            "avgtemp_f": day["day"]["avgtemp_f"],
                            "condition": day["day"]["condition"]
                        }
                    })
            if "forecast" in data and "forecastday" in data["forecast"]:
                data["forecast"]["forecastday"] = forecast_filtered_data
            weather_data_instance.forecast_response = data
            weather_data_instance.save(update_fields=['forecast_response'])

            try:
                # PARSER_PROMPT=f" One man in  {city}, and the current weather is {weather_data_instance.forecast_response} suggest the {weather_data_instance.gender} for this gender give me the which type of cloths good for him or her, and return the beauty suggestion for this temparature points in one list, and in aniother list suggest the products sutiable in amazon,flipkart products within the list. for these products dont need API, just use the amazon queryparams and return the list of products.  "
                PARSER_PROMPT =f"""
                 One person in {city}, with the current weather being {weather_data_instance.forecast_response}, is advised to dress accordingly. Considering the {weather_data_instance.gender}, please provide suitable clothing suggestions for{weather_data_instance.gender} category. Also, list beauty suggestions appropriate for this temperature in one list. In another list, suggest relevant products from Amazon and Flipkart. For these products, you do not need to use an API, just use Amazon's india query parameters to return the product links.

suggestions: []

products: [], send it in the json format and without any code blocks like ```json strings.

                """
                genai.configure(api_key=GOOGLE_API_KEY)
                model = genai.GenerativeModel('gemini-1.5-flash')
                response = model.generate_content([str(weather_data_instance.forecast_response), PARSER_PROMPT])
                res_text = str(response.text)
                cleaned_text =res_text
                try:
                    result_data = json.loads(cleaned_text)
                except Exception as e:
                    result_data = cleaned_text
                weather_data_instance.ai_suggestion =result_data
                weather_data_instance.save()
                
                new_suggestions =weather_data_instance.ai_suggestion.get("suggestions")
                new_products = weather_data_instance.ai_suggestion.get("products")
                weather_data_instance.ai_suggestion =new_suggestions
                weather_data_instance.product_suggestion =new_products
                weather_data_instance.save()
            except Exception as e:
                print(f"An error occurred: {e}")
    except requests.RequestException as e:
        print(f"An error occurred for {city}: {e}")


def run_in_thread(target, *args):
    thread = threading.Thread(target=target, args=args)
    thread.start()
    return thread
