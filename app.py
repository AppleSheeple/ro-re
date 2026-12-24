from flask import Flask, redirect, request
import requests

app = Flask(__name__)

@app.route('/<int:channel_id>')
def redirect_to_secured_url(channel_id):
    try:
        # Construct the API request URL
        #api_url = f"https://ticket.roya-tv.com/api/v5/fastchannel/{channel_id}?device_type=1"
        api_url = f"https://backend.roya.tv/api/v01/playback/fastchannel/{channel_id}"
        
        # Make the GET request to the API
        response = requests.get(api_url)
        
        # Check if the request was successful
        response.raise_for_status()
        
        # Parse the JSON response
        json_response = response.json()
        
        # Extract the secured URL
        secured_url = json_response['data']['secured_url']
        
        # Redirect to the secured URL
        return redirect(secured_url)
    
    except requests.RequestException as e:
        # Handle any request-related errors
        return f"Error fetching secured URL: {str(e)}", 500
    except (KeyError, ValueError) as e:
        # Handle JSON parsing errors
        return f"Error parsing response: {str(e)}", 500

if __name__ == '__main__':
    app.run(debug=True)
