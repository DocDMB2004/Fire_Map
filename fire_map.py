import plotly.express as px
import csv
import pandas as pd

from pathlib import Path

class FireMap:
    """Class to hold information and map global fires."""

    def __init__(self):
        """Init method for class FireMap. Instantiate objects and/or variables here."""

        self.lines = None # List to hold the lines (None avoids type confusion)

        self.longitudes = [] # List to hold all of the longitude data
        self.latitudes = [] # List to hold all of the latitude data
        self.brightness = [] # List to hold the brightness of the fires

    def read_file(self, path):
        """Method to read the file and put it into a Python object."""

        if self.lines is None: # Check to see if self.lines is already loaded to avoide re-loading the data (Prevents re-reading)
            path = Path(path) # Get the path of the file
            self.lines = path.read_text(encoding='utf-8').splitlines() #Read the data into lines using read_text() and splitlines()

        return self.lines # Return the data
    
    # Debugging method to make sure that the data is printing correctly. 
    #def print_data(self, path):
    #    """Method to print the data."""

    #   print_lines = self.read_file(path) # Call the method read_file for Debugging reasons
    #    print(print_lines) # Debugging code will remove when working

    def print_header(self):
        """Method to print the header of the data file."""

        reader = csv.reader(self.lines) # Create the iterator and put it into object reader

        header = next(reader) # Get the header info
        print(f"header: {header}") # Debugging code will remove when working

    def get_data(self):
        """Method to get the data from the file and print each row of the csv file."""

        reader = csv.reader(self.lines) # Call reader on lines and put it into the iterator self.reader
        header = next(reader) # Parse the header into self.header

        for fire in reader:
            print(f"fire: {fire}")

    def get_longitudes(self):
        """Method to get the index and longitude data from the fire file."""

        self.longitudes = [] # Clear the list to hold all of the longitudes so that we do not keep adding the same data

        reader = csv.DictReader(self.lines) # Create a new iterator using the reader() method and passing it self.lines

        self.longitudes = [float(row['longitude']) for row in reader] # List comprehension - VERY Pythonic
        #print(f"self.longitudes: {self.longitudes}") # Printing is good for debugging but returning is better for real use

        return self.longitudes # Return list of longitudes
    
    
    def get_latitudes(self):
        """Method to get the latitude of data from the fire file."""

        self.latitudes = [] # Clear the list to hold all of the latitudes so that we do not keep adding the same data

        reader = csv.DictReader(self.lines) # Create a new iterator using the reader() method and passing it self.lines

        self.latitudes = [float(row['latitude']) for row in reader] # List comprehension - VERY Pythonic
        #print(f"self.latitudes: {self.latitudes}") # Printing is good for debugging but returning is better for real use

        return self.latitudes # Return list of latitudes

    def get_brightness(self):
        """Method to get the brightness of the fires."""

        self.brightness = [] # Clear the brightness list

        reader = csv.DictReader(self.lines) # Put the lines into the dictionary (iterator) reader

        self.brightness = [float(row['brightness']) for row in reader] # List comprehension to get the brightness from the row in reader for loop. VERY Pythonic
        print(f"self.brightness: {self.brightness}") # Debugging code will remove when working
        return self.brightness # Return self.brightness list for using later on
    
    def to_data_frame(self):
        """Method to return a dataframe."""

        reader = csv.DictReader(self.lines) # Call DictReader on self.lines
        df = pd.DataFrame(reader) # Take reader and put it into a DataFrame called df (local)

        df["latitude"] = df["latitude"].astype(float) # Cast as a float
        df["longitude"] = df["longitude"].astype(float) # Cast as a float
        df["brightness"] = df["brightness"].astype(float) # Cast as a float
        
        return df # Return the dataframe

    def graph_data(self, df):
        """Method to graph the data from the fire files."""
        
        fig = px.scatter_geo(df, lat='latitude', lon='longitude', size='brightness', projection='natural earth', color='brightness')
        fig.update_layout(title={'text':'Global Fires', 'x':0.5,})
        fig.show()

if __name__ == '__main__':
    fm_usa = FireMap() # Instantiate an Object of Firemap

    fm_usa.read_file('C:/Users/Craig/Desktop/python_work/Chapter_16/fire_data/modis_2024_all_countries/modis/2024/modis_2024_United_States.csv') # Call Read Fire File for the USA Fire file
    #fm_usa.get_longitudes() # Call the method get_longitude() to get the longitude data from the file
    #fm_usa.get_latitudes() # Call the method get_latitude to get the latitude data from the file
    #fm_usa.get_brightness() # Call the method get_brightness to get the brightness data from the file
    df_usa = fm_usa.to_data_frame()
    #fm_usa.graph_data() # Call the method to graph the data
    
    fm_uk = FireMap() # Instantiate an Object of Firemap

    fm_uk.read_file('C:/Users/Craig/Desktop/python_work/Chapter_16/fire_data/modis_2024_all_countries/modis/2024/modis_2024_United_Kingdom.csv') # Call Read Fire File for the USA Fire file
    #fm_uk.get_longitudes() # Call the method get_longitude() to get the longitude data from the file
    #fm_uk.get_latitudes() # Call the method get_latitude to get the latitude data from the file
    #fm_uk.get_brightness() # Call the method get_brightness to get the brightness data from the file
    df_uk = fm_uk.to_data_frame()

    # Combine into one Data Frame
    df_all = pd.concat([df_usa, df_uk], ignore_index=True)

    fm = FireMap() # Create an instance of FireMap
    fm.graph_data(df_all) # Call graph_data()
