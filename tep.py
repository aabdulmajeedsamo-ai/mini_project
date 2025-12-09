import statistics

# --- 1. Data Storage and Input ---

def get_data():
    """
    Function to input and store the 7 days of temperature data.
    Returns: A list of temperatures and a dictionary mapping days to temps.
    """
    print("--- 🌡️ Data Input (Enter Temperatures) ---")
    
    # 7 standard day names
    day_names = [
        "Day 1 (Mon)", "Day 2 (Tue)", "Day 3 (Wed)",
        "Day 4 (Thu)", "Day 5 (Fri)", "Day 6 (Sat)", "Day 7 (Sun)"
    ]
    
    temperatures = []
    daily_temps = {}
    
    # Use a loop to gather input for all 7 days
    for day in day_names:
        while True:
            try:
                # Use float() to accept decimal temperatures
                temp = float(input(f"Enter temperature for {day} (in °C): "))
                temperatures.append(temp)
                daily_temps[day] = temp
                break
            except ValueError:
                print("Invalid input. Please enter a valid number.")
                
    print("\n✅ Data entry complete.")
    # Store data using Lists (temperatures) and Dictionaries (daily_temps)
    return temperatures, daily_temps

# --- 2. Statistical Analysis (Functions) ---

def analyze_temperatures(temps_list):
    """
    Finds the highest, lowest, and average temperature using built-in functions.
    """
    if not temps_list:
        return 0, 0, 0
        
    # Find Highest, Lowest, and Average
    highest = max(temps_list) 
    lowest = min(temps_list)  
    average = sum(temps_list) / len(temps_list)

    print("\n--- 📊 Statistical Analysis ---")
    print(f"Highest Temperature: {highest}°C")
    print(f"Lowest Temperature: {lowest}°C")
    print(f"Average Temperature: {average:.2f}°C") 
    
    return highest, lowest, average

# --- 3. Categorization (Conditionals & List Comprehensions) ---

def categorize_day(temp, avg):
    """ Categorizes a single temperature based on the weekly average."""
    
    # Define thresholds relative to the average
    HOT_THRESHOLD = avg + 1.5  # More than 1.5°C above average is Hot
    COLD_THRESHOLD = avg - 1.5 # More than 1.5°C below average is Cold

    if temp >= HOT_THRESHOLD:
        return "Hot 🔥"
    elif temp <= COLD_THRESHOLD:
        return "Cold ❄️"
    else:
        return "Normal 🌤️"

def categorize_all(daily_temps_dict, avg):
    """Categorizes all days and displays the results."""
    print("\n--- 🏷️ Day Categorization ---")
    
    categories = [
        (day, daily_temps_dict[day], categorize_day(temp, avg)) 
        for day, temp in daily_temps_dict.items()
    ]
    
    for day, temp, category in categories:
        print(f"{day}: {temp}°C -> **{category}**")
    
    return categories

def show_sorted_temps(temps_list):
    """Shows temperatures sorted from lowest to highest."""
    
   
    sorted_list = sorted(temps_list) 
    print("\n--- 📈 Sorted Temperatures (Low to High) ---")
    print(f"Sorted List: {sorted_list}°C")

def analyze_trends(temps_list):
    """Analyzes for consecutive upward, downward, or stable temperature trends."""
    print("\n--- 📉 Weather Trend Analysis ---")
    
    trends = []
    for i in range(1, len(temps_list)):
        current_temp = temps_list[i]
        prev_temp = temps_list[i-1]
        
        if current_temp > prev_temp:
            trends.append("Upward ⬆️") 
        elif current_temp < prev_temp:
            trends.append("Downward ⬇️") 
        else:
            trends.append("Stable ➡️") 
    if trends:
        print("Day-to-day temperature change:")
        for i, trend in enumerate(trends):
           
            print(f"Change from Day {i+1} to Day {i+2}: {trend}")
            
        most_common_trend = statistics.mode(trends)
        print(f"\nOverall, the most frequent trend for the week was: **{most_common_trend}**")


def run_analyzer():
    """Main function that executes the entire project workflow."""
    print("==============================================")
    print("         MINI PROJECT: Weather & Temperature Analyzer")
    print("==============================================")
    
    temperatures, daily_temps = get_data()
    
    if not temperatures:
        print("No data available to analyze.")
        return
        
    highest_temp, lowest_temp, average_temp = analyze_temperatures(temperatures)
    
    categorize_all(daily_temps, average_temp)
    
    # 4. Sorted Temperatures
    show_sorted_temps(temperatures)
    
   
    analyze_trends(temperatures)

if __name__ == "__main__":
    run_analyzer()
