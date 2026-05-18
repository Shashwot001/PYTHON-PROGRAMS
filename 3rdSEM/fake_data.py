#import section
from faker import Faker                 
from faker.providers import internet   
import csv                             

# Function to generate fake user data
def generate_user_data(num_of_users):
    fake = Faker()                     # Create Faker object
    fake.add_provider(internet)        # Add internet provider
    user_data = []                     # List to store users

    for _ in range(num_of_users):      # Loop for number of users 
        user = {                       # Fake DATA
            'Name': fake.name(),                      
            'Email': fake.free_email(),              
            'Phone Number': fake.phone_number(),      
            'Birthdate': fake.date_of_birth(),        
            'Address': fake.address(),              
            'City': fake.city(),                    
            'Country': fake.country(),                
            'ZIP Code': fake.zipcode(),               
            'Job Title': fake.job(),                  
            'Company': fake.company(),                
            'IP Address': fake.ipv4_private(),        
            'Credit Card Number': fake.credit_card_number(),  
            'Username': fake.user_name(),             
            'Website': fake.url(),                    
            'SSN': fake.ssn()                         
        }
        user_data.append(user)        # Add user to list

    return user_data                  # Return all users


# Function to save data to CSV
def save_to_csv(data, filename):
    if not data:                      # Check if data exists
        print("[-] No data to save.")
        return

    keys = data[0].keys()             # Get column names

    with open(filename, 'w', newline='') as output_file:  # Open file
        writer = csv.DictWriter(output_file, fieldnames=keys)  # Create writer
        writer.writeheader()          # Write header
        writer.writerows(data)        # Write all rows

    print(f'[+] Data saved to {filename} successfully.')  


# Function to save data to text file
def save_to_text(data, filename):
    with open(filename, 'w') as file:  # Open file
        for user in data:              # Loop through users
            for key, value in user.items():  # Loop fields
                file.write(f"{key}: {value}\n")  # Write data
            file.write("\n")           # Space between users

    print(f'[+] Data saved to {filename} successfully.') 


# Function to print data on screen
def print_data_vertically(data):
    for user in data:                 # Loop users
        for key, value in user.items():  # Loop fields
            print(f"{key}: {value}")  # Print field
        print()                       # Space between users


# Main program starts here
number_of_users = int(input("[!] Enter the number of users to generate: "))  # Get input
user_data = generate_user_data(number_of_users)  # Generate data

save_option = input("[?] Do you want to save the data to a file? (yes/no): ").lower()  # Ask user

if save_option == 'yes':
    file_type = input("[!] Enter file type (csv/txt/both): ").lower()  # Ask file type

    if file_type == 'csv' or file_type == 'both':
        custom_filename_csv = input("[!] Enter the CSV filename (without extension): ")
        filename_csv = f"{custom_filename_csv}.csv"
        save_to_csv(user_data, filename_csv)  # Save CSV

    if file_type == 'txt' or file_type == 'both':
        custom_filename_txt = input("[!] Enter the TXT filename (without extension): ")
        filename_txt = f"{custom_filename_txt}.txt"
        save_to_text(user_data, filename_txt)  # Save TXT

    if file_type not in ['csv', 'txt', 'both']:
        print("[-] Invalid file type. Data not saved.")  # Error message
else:
    print_data_vertically(user_data)  # Print if not saving


   