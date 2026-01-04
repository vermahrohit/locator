import pandas as pd
# This is a code that allows you to pull the data from the internet
import requests
proxy = ""  # In case you need a proxy
proxies = {"http": proxy, "https": proxy}
sesion = requests.Session()
sesion.proxies = proxies

# Then we read the data sample that we found on the internet.
buildings= pd.read_csv("Starbucks in California.csv")
buildings.head()
pd.value_counts(pd.Series(buildings['Drive-Thru']))

#Create the text of the address we want to send to Google
i=3
##### https://www.shanelynn.ie/batch-geocoding-in-python-with-google-geocoding-api/
address= str(buildings['Name'][i])
key="" #### Insert your own api key here
print(address)
geocode_url = "https://maps.googleapis.com/maps/api/geocode/json?address={}&key="+key+format(address)
geocode_url

#send the request and parse through the JSON we get back to get all the fields we need

results = requests.get(geocode_url)
# Results will be in JSON format - convert to dict using requests functionality
results = results.json()
if len(results['results']) == 0:
    output = {
        "formatted_address" : None,
        "latitude": None,
        "longitude": None,
        "accuracy": None,
        "google_place_id": None,
        "type": None,
        "postcode": None
    }
else:    
    answer = results['results'][0]
    output = {
        "formatted_address" : answer.get('formatted_address'),
        "latitude": answer.get('geometry').get('location').get('lat'),
        "longitude": answer.get('geometry').get('location').get('lng'),
        "accuracy": answer.get('geometry').get('location_type'),
        "google_place_id": answer.get("place_id"),
        "type": ",".join(answer.get('types')),
        "postcode": ",".join([x['long_name'] for x in answer.get('address_components') 
                                if 'postal_code' in x.get('types')])
    }
#loop, geocode each address in the file and add the 
#latitude and longitude to the original dataframe and save it all
###Geocode address
lats=[]
longs=[]
geocodes=[]
accuracy_list=[]
for i in range(len(buildings)):
    #i=3
    ##### https://www.shanelynn.ie/batch-geocoding-in-python-with-google-geocoding-api/
    address= str(buildings['Name'][i])
    key="" #### Insert your own api key here
    print(address)
    geocode_url = "https://maps.googleapis.com/maps/api/geocode/json?address={}&key="+key+format(address)
    results = requests.get(geocode_url)
    # Results will be in JSON format - convert to dict using requests functionality
    results = results.json()
    if len(results['results']) == 0:
        output = {
            "formatted_address" : None,
            "latitude": None,
            "longitude": None,
            "accuracy": None,
            "google_place_id": None,
            "type": None,
            "postcode": None
        }
    else:    
        answer = results['results'][0]
        output = {
            "formatted_address" : answer.get('formatted_address'),
            "latitude": answer.get('geometry').get('location').get('lat'),
            "longitude": answer.get('geometry').get('location').get('lng'),
            "accuracy": answer.get('geometry').get('location_type'),
            "google_place_id": answer.get("place_id"),
            "type": ",".join(answer.get('types')),
            "postcode": ",".join([x['long_name'] for x in answer.get('address_components') 
                                  if 'postal_code' in x.get('types')])
        }

    lat=str(output['latitude'])
    long=str(output['longitude'])
    ##sqft=buildings['Sqft'][i]
    latlong=str(output['latitude'])+","+ str(output['longitude'])  
    accuracy=str(output['accuracy'])
    geocodes.append(latlong)
    lats.append(lat)
    longs.append(long)
    accuracy_list.append(accuracy)
buildings['geocodes']=geocodes
buildings['lat1']=lats
buildings['long2']=longs
buildings['accuracy']=accuracy_list

import pickle   
output = open('sb_buildings_drivein_geocoded.pkl', 'wb')
pickle.dump(buildings, output)
output.close()  