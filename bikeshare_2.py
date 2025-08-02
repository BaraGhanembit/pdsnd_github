import time
import pandas as pd
import numpy as np

CITY_DATA = {
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv'
}
MONTH_NAMES = {
    1: 'january', 2: 'february', 3: 'march', 4: 'april', 5: 'may', 6: 'june'
}
MONTH_NUMBERS = {
    'january': 1, 'february': 2, 'march': 3, 'april': 4, 'may': 5, 'june': 6
}
DAY_NAMES = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.
    Implements robust error handling and case-insensitivity for user inputs.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')

    # Get user input for city (chicago, new york city, washington).
    while True:
        city = input("Would you like to see data for Chicago, New York City, or Washington?\n").lower()
        if city in CITY_DATA:
            break
        else:
            print("Invalid city. Please choose from 'Chicago', 'New York City', or 'Washington'.")

    # Get user input for filter choice (month, day, or none).
    while True:
        filtering_choice = input("Would you like to filter the data by 'month', 'day', or 'none'?\n").lower()
        if filtering_choice in ['month', 'day', 'none']:
            break
        else:
            print("Invalid filter choice. Please enter 'month', 'day', or 'none'.")

    month = 'all'
    day = 'all'

    # ... (inside get_filters) ...
    if filtering_choice == 'month':
        while True:
            month = input("Which month? (January, February, March, April, May, June) or 'all'?\n").lower()
            # MODIFIED LINE: Used MONTH_NUMBERS for validation
            if month in MONTH_NUMBERS or month == 'all':
                break
            else:
                print("Invalid month. Please choose from January, February, March, April, May, June, or 'all'.")
    elif filtering_choice == 'day':
        while True:
            day = input("Which day of the week? (Sunday, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday) or 'all'?\n").lower()
            # MODIFIED LINE: Used DAY_NAMES for validation
            if day in DAY_NAMES or day == 'all':
                break
            else:
                print("Invalid day. Please choose from Sunday, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, or 'all'.")
# ...

    print('#'*50)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.
    Converts 'Start Time' to datetime objects and extracts month, day of week, and hour.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """
    # Load data file into a dataframe
    df = pd.read_csv(CITY_DATA[city])

    # Convert the 'Start Time' column to datetime objects
    df['Start Time'] = pd.to_datetime(df['Start Time'])

    # Extract month, day of week, and hour from 'Start Time' to create new columns
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name() # Use .dt.day_name() for full day names
    df['hour'] = df['Start Time'].dt.hour

    # Filter by month if applicable
    if month != 'all':
        # Use the index of the months list to get the corresponding integer
        months_list = ['january', 'february', 'march', 'april', 'may', 'june']
        month_num = months_list.index(month) + 1
        df = df[df['month'] == month_num]

    # Filter by day of week if applicable
    if day != 'all':
        # Ensure 'day' matches the format produced by .dt.day_name() (e.g., 'Monday')
        df = df[df['day_of_week'] == day.title()]

    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # Display the most common month
    # df['month'] is already created in load_data
    most_common_month_num = df['month'].mode()[0]
    # Map month number to month name for display
    months_map = {1: "January", 2: "February", 3: "March", 4: "April", 5: "May", 6: "June"}
    print(f"Most Common Month: {months_map.get(most_common_month_num, 'N/A')}")

    # Display the most common day of week
    # df['day_of_week'] is already created in load_data
    most_common_day_of_week = df['day_of_week'].mode()[0]
    print(f"Most Common Day of Week: {most_common_day_of_week}")

    # Display the most common start hour
    # df['hour'] is already created in load_data
    most_common_start_hour = df['hour'].mode()[0]
    ampm = "AM" if most_common_start_hour < 12 else "PM"
    display_hour = most_common_start_hour if most_common_start_hour <= 12 else most_common_start_hour - 12
    if display_hour == 0: # Handle midnight (00:xx should be 12 AM)
        display_hour = 12
    print(f"Most Common Start Hour: {display_hour} {ampm}")

    print(f"\nThis took {time.time() - start_time:.2f} seconds.")
    print('#'*50)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # Display most commonly used start station
    most_common_start_station = df['Start Station'].mode()[0]
    print(f"Most Common Start Station: {most_common_start_station}")

    # Display most commonly used end station
    most_common_end_station = df['End Station'].mode()[0]
    print(f"Most Common End Station: {most_common_end_station}")

    # Display most frequent combination of start station and end station trip
    # Create a temporary column for the combined trip for easy mode calculation
    df['Station Trip'] = df['Start Station'] + " to " + df['End Station']
    most_frequent_trip_combo = df['Station Trip'].mode()[0]
    print(f"Most Frequent Combination of Start and End Station Trip: {most_frequent_trip_combo}")

    print(f"\nThis took {time.time() - start_time:.2f} seconds.")
    print('#'*50)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # Display total travel time
    total_travel_time_seconds = df['Trip Duration'].sum()
    total_hours, remainder_minutes = divmod(total_travel_time_seconds, 3600)
    total_minutes, total_seconds = divmod(remainder_minutes, 60)
    print(f"Total Travel Time: {int(total_hours)} hours, {int(total_minutes)} minutes, {int(total_seconds)} seconds.")

    # Display mean travel time
    mean_travel_time_seconds = df['Trip Duration'].mean()
    mean_hours, remainder_mean_minutes = divmod(mean_travel_time_seconds, 3600)
    mean_minutes, mean_seconds = divmod(remainder_mean_minutes, 60)
    print(f"Mean Travel Time: {int(mean_hours)} hours, {int(mean_minutes)} minutes, {int(mean_seconds)} seconds.")

    print(f"\nThis took {time.time() - start_time:.2f} seconds.")
    print('#'*50)


def user_stats(df, city):
    """Displays statistics on bikeshare users (user types, gender, and birth year)."""

    if df.empty:
        print("No data to analyze after filters have been applied.")
        print('#'*50)
        return
    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # Display counts of user types
    print("Counts of User Types:")
    user_types_counts = df['User Type'].value_counts()
    print(user_types_counts)

    # Display counts of gender
    print('\nCounts of User Gender:')
    if 'Gender' in df.columns:
        gender_counts = df['Gender'].value_counts()
        print(gender_counts)
    else:
        print(f"Sorry, no gender data available for {city.title()} City.")

    # Display earliest, most recent, and most common year of birth
    print('\nCounts of User Birth Year:')
    if 'Birth Year' in df.columns:
        # Convert 'Birth Year' to integer, handling potential NaN values gracefully.
        # Use .dropna() to ensure calculations are on valid numbers.
        birth_years = df['Birth Year'].dropna().astype(int)
        if not birth_years.empty:
            earliest_birth_year = birth_years.min()
            most_recent_birth_year = birth_years.max()
            most_common_birth_year = birth_years.mode()[0]

            print(f"Earliest Year of Birth: {earliest_birth_year}")
            print(f"Most Recent Year of Birth: {most_recent_birth_year}")
            print(f"Most Common Birth Year: {most_common_birth_year}")
        else:
            print("No valid birth year data available for calculations.")
    else:
        print(f"Sorry, no birth year data available for {city.title()} City.")

    print(f"\nThis took {time.time() - start_time:.2f} seconds.")
    print('#'*50)


def display_raw_data(df):
    """
    Prompts the user if they want to see 5 lines of raw data,
    displays that data if the answer is 'yes', and continues iterating
    these prompts and displaying the next 5 lines of raw data at each iteration.
    Stops when the user says 'no' or there is no more raw data to display.

    Args:
        df (DataFrame): The pandas DataFrame containing the bikeshare data.
    """
    i = 0
    while True:
        view_data = input("\nWould you like to see 5 lines of raw data? Enter 'yes' or 'no'.\n").lower()
        if view_data != 'yes':
            break
        
        # Check if there's enough data to display 5 more rows
        if i >= len(df):
            print("No more raw data to display.")
            break
        
        print(df.iloc[i:i+5])
        i += 5

def main():
    """
    Main function to run the bikeshare data exploration script.
    It repeatedly asks for user input, loads data, calculates and displays statistics,
    and offers to show raw data and restart the analysis.
    """
    while True:
        city, month, day = get_filters()
        print(f"Analyzing data for {city.title()}, filtered by month: {month.title()}, day: {day.title()}.")

        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df, city)
        #display_raw_data(df)

        restart = input('\nWould you like to restart the analysis? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break

if __name__ == "__main__":
    main()